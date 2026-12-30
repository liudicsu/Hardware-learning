#!/usr/bin/env python3
"""canfd_bittiming_tdc_toy.py: Linux SocketCAN bit-timing & TDC toy model (stdlib).

Reproduces the integer search in drivers/net/can/dev/calc_bittiming.c
(can_update_sample_point, can_calc_bittiming, can_calc_tdco) and
include/linux/can/bittiming.h (can_bit_time, can_get_relative_tdco) at
torvalds/linux commit b5746b3e8ea4a8a4df776e0864322028d4f5e4b1, then runs
a deterministic CRN Monte Carlo eye-margin comparison of TDC-AUTO, no-TDC,
and manual fixed-TDCV across three regimes (including a pre-declared lose
regime under bus-ringing TDCV noise).

All Monte Carlo numbers are simulated toy outputs, not real CAN bus scopes.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

CAN_SYNC_SEG = 1
CAN_CALC_MAX_ERROR = 50  # tenths of a percent (5.0 %)
CAN_CTRLMODE_TDC_AUTO = 1 << 0
CAN_CTRLMODE_TDC_MANUAL = 1 << 1
CAN_CTRLMODE_FD_TDC_MASK = CAN_CTRLMODE_TDC_AUTO | CAN_CTRLMODE_TDC_MANUAL

SEEDS = (0, 1, 2, 3, 4)
N_FRAMES = 200
F_CLK_HZ = 80_000_000
T_CLK_NS = 1e9 / F_CLK_HZ  # 12.5 ns exact clock period (vs floor tq = 12 ns)
T_BIT_4M_NS = 250.0  # 4 Mbit/s data bit time
EYE_OPEN_NS = 100.0  # 40 % of 250 ns bit (settling / asymmetry margin)
EYE_CLOSE_NS = 225.0  # 90 % of 250 ns bit (trailing edge margin)
TDCV_FIXED_TC = 16  # 16 * 12.5 ns = 200.0 ns nominal calibration


@dataclass(frozen=True)
class BitTimingConst:
    tseg1_min: int
    tseg1_max: int
    tseg2_min: int
    tseg2_max: int
    sjw_max: int
    brp_min: int
    brp_max: int
    brp_inc: int


@dataclass(frozen=True)
class TdcConst:
    tdcv_min: int
    tdcv_max: int
    tdco_min: int
    tdco_max: int
    tdcf_min: int
    tdcf_max: int


@dataclass
class BitTiming:
    bitrate: int
    sample_point: int
    tq: int
    prop_seg: int
    phase_seg1: int
    phase_seg2: int
    sjw: int
    brp: int


def can_bit_time(bt: BitTiming) -> int:
    return CAN_SYNC_SEG + bt.prop_seg + bt.phase_seg1 + bt.phase_seg2


def can_update_sample_point(
    btc: BitTimingConst, sample_point_nominal: int, tseg: int
) -> tuple[int, int, int, int]:
    best_sp_err = (1 << 32) - 1
    best_sp = 0
    best_tseg1 = 0
    best_tseg2 = 0

    for i in (0, 1):
        tseg2 = (
            tseg
            + CAN_SYNC_SEG
            - (sample_point_nominal * (tseg + CAN_SYNC_SEG)) // 1000
            - i
        )
        tseg2 = max(btc.tseg2_min, min(tseg2, btc.tseg2_max))
        tseg1 = tseg - tseg2
        if tseg1 > btc.tseg1_max:
            tseg1 = btc.tseg1_max
            tseg2 = tseg - tseg1

        sp = 1000 * (tseg + CAN_SYNC_SEG - tseg2) // (tseg + CAN_SYNC_SEG)
        sp_err = abs(sample_point_nominal - sp)

        if sp <= sample_point_nominal and sp_err < best_sp_err:
            best_sp = sp
            best_sp_err = sp_err
            best_tseg1 = tseg1
            best_tseg2 = tseg2

    return best_sp, best_tseg1, best_tseg2, best_sp_err


def can_sjw_check(
    btc: BitTimingConst, phase_seg1: int, phase_seg2: int, sjw: int
) -> None:
    if sjw < 1:
        raise ValueError(f"sjw: {sjw} less than 1")
    if sjw > btc.sjw_max:
        raise ValueError(f"sjw: {sjw} greater than max sjw: {btc.sjw_max}")
    if sjw > phase_seg1:
        raise ValueError(f"sjw: {sjw} greater than phase-seg1: {phase_seg1}")
    if sjw > phase_seg2:
        raise ValueError(f"sjw: {sjw} greater than phase-seg2: {phase_seg2}")


def can_calc_bittiming(
    target_bitrate: int,
    f_clk: int,
    btc: BitTimingConst,
    sample_point_req: int = 0,
) -> BitTiming:
    if sample_point_req:
        sp_nom = sample_point_req
    elif target_bitrate > 800_000:
        sp_nom = 750
    elif target_bitrate > 500_000:
        sp_nom = 800
    else:
        sp_nom = 875

    best_br_err = (1 << 32) - 1
    best_sp_err = (1 << 32) - 1
    best_tseg = 0
    best_brp = 0

    tseg_hi = (btc.tseg1_max + btc.tseg2_max) * 2 + 1
    tseg_lo = (btc.tseg1_min + btc.tseg2_min) * 2
    for tseg in range(tseg_hi, tseg_lo - 1, -1):
        tsegall = CAN_SYNC_SEG + tseg // 2
        brp = f_clk // (tsegall * target_bitrate) + (tseg % 2)
        brp = (brp // btc.brp_inc) * btc.brp_inc
        if brp < btc.brp_min or brp > btc.brp_max:
            continue

        bitrate = f_clk // (brp * tsegall)
        br_err = abs(target_bitrate - bitrate)
        if br_err > best_br_err:
            continue
        if br_err < best_br_err:
            best_sp_err = (1 << 32) - 1

        _, _, _, sp_err = can_update_sample_point(btc, sp_nom, tseg // 2)
        if sp_err >= best_sp_err:
            continue

        best_sp_err = sp_err
        best_br_err = br_err
        best_tseg = tseg // 2
        best_brp = brp

        if br_err == 0 and sp_err == 0:
            break

    if best_br_err:
        err_tenths = (best_br_err * 1000) // target_bitrate
        if err_tenths > CAN_CALC_MAX_ERROR:
            raise ValueError(f"bitrate error {err_tenths / 10:.1f} % exceeds limit")

    sp, tseg1, tseg2, _ = can_update_sample_point(btc, sp_nom, best_tseg)
    tq = (best_brp * 1_000_000_000) // f_clk
    prop_seg = tseg1 // 2
    phase_seg1 = tseg1 - prop_seg
    phase_seg2 = tseg2
    sjw = max(1, min(phase_seg1, phase_seg2 // 2))
    can_sjw_check(btc, phase_seg1, phase_seg2, sjw)
    real_bitrate = f_clk // (best_brp * (CAN_SYNC_SEG + tseg1 + tseg2))

    return BitTiming(
        bitrate=real_bitrate,
        sample_point=sp,
        tq=tq,
        prop_seg=prop_seg,
        phase_seg1=phase_seg1,
        phase_seg2=phase_seg2,
        sjw=sjw,
        brp=best_brp,
    )


def can_calc_tdco(
    dbt: BitTiming,
    tdc_const: TdcConst | None,
    ctrlmode_in: int = 0,
    ctrlmode_supported: int = CAN_CTRLMODE_FD_TDC_MASK,
) -> tuple[int, int, int, int]:
    """Return (tdc_enabled, tdco, sample_point_in_tc, relative_tdco)."""
    sp_in_tc = (CAN_SYNC_SEG + dbt.prop_seg + dbt.phase_seg1) * dbt.brp
    tdc_auto = CAN_CTRLMODE_FD_TDC_MASK & CAN_CTRLMODE_TDC_AUTO

    if tdc_const is None or not (ctrlmode_supported & tdc_auto):
        return 0, 0, sp_in_tc, -sp_in_tc

    ctrlmode = ctrlmode_in & ~CAN_CTRLMODE_FD_TDC_MASK
    tdco = 0
    if dbt.brp in (1, 2):
        if sp_in_tc < tdc_const.tdco_min:
            return 0, 0, sp_in_tc, -sp_in_tc
        tdco = min(sp_in_tc, tdc_const.tdco_max)
        ctrlmode |= tdc_auto

    enabled = 1 if (ctrlmode & CAN_CTRLMODE_TDC_AUTO) else 0
    rel_tdco = tdco - sp_in_tc
    return enabled, tdco, sp_in_tc, rel_tdco


def mean_sd(vals: list[float]) -> tuple[float, float]:
    m = sum(vals) / len(vals)
    var = sum((x - m) ** 2 for x in vals) / len(vals)
    return m, math.sqrt(var)


def eval_regime(
    name: str,
    tau_mean_ns: float,
    tau_sd_ns: float,
    tdcv_bias_ns: float,
    tdcv_noise_sd_ns: float,
    tdco_tc: int,
    sp_tc: int,
) -> dict[str, tuple[float, float, float, float]]:
    arms = ("A_tdc_auto", "B_no_tdc", "C_tdc_manual_fixed")
    pass_by_arm: dict[str, list[float]] = {a: [] for a in arms}
    err_by_arm: dict[str, list[float]] = {a: [] for a in arms}

    for seed in SEEDS:
        rng = random.Random(seed * 1009 + sum(ord(c) for c in name))
        hits = {a: 0 for a in arms}
        abs_err_sum = {a: 0.0 for a in arms}
        target_offset_ns = sp_tc * T_CLK_NS  # 187.5 ns into RX bit

        for _ in range(N_FRAMES):
            tau_loop = rng.gauss(tau_mean_ns, tau_sd_ns)
            eps_tdcv = rng.gauss(tdcv_bias_ns, tdcv_noise_sd_ns)

            # Arm A: TDC-AUTO measures TDCV in clock periods (clamped 0..127)
            tdcv_meas_tc = max(0, min(127, round((tau_loop + eps_tdcv) / T_CLK_NS)))
            ssp_a = (tdcv_meas_tc + tdco_tc) * T_CLK_NS
            off_a = ssp_a - tau_loop

            # Arm B: No TDC, samples at primary sample point only
            off_b = sp_tc * T_CLK_NS - tau_loop

            # Arm C: Manual fixed TDCV calibrated at nominal 200 ns (16 tc)
            ssp_c = (TDCV_FIXED_TC + tdco_tc) * T_CLK_NS
            off_c = ssp_c - tau_loop

            for arm, off in (
                ("A_tdc_auto", off_a),
                ("B_no_tdc", off_b),
                ("C_tdc_manual_fixed", off_c),
            ):
                if EYE_OPEN_NS <= off <= EYE_CLOSE_NS:
                    hits[arm] += 1
                abs_err_sum[arm] += abs(off - target_offset_ns)

        for a in arms:
            pass_by_arm[a].append(hits[a] / N_FRAMES)
            err_by_arm[a].append(abs_err_sum[a] / N_FRAMES)

    out: dict[str, tuple[float, float, float, float]] = {}
    for a in arms:
        pm, psd = mean_sd(pass_by_arm[a])
        em, esd = mean_sd(err_by_arm[a])
        out[a] = (pm, psd, em, esd)
    return out


def main() -> None:
    print("official_first_run: true | code_change_after_first_run: none")
    print(f"protocol: SEEDS={SEEDS} N_FRAMES={N_FRAMES} f_clk={F_CLK_HZ} Hz T_clk={T_CLK_NS:.1f} ns")
    print(f"clock_note: floor_tq_brp1={(1 * 10**9) // F_CLK_HZ} ns != true_T_clk={T_CLK_NS:.1f} ns; tdco=15 -> 187.5 ns (not 180.0 ns)")

    es582_arb = BitTimingConst(2, 256, 2, 128, 128, 1, 512, 1)
    es582_data = BitTimingConst(2, 32, 1, 16, 8, 1, 32, 1)
    es582_tdc = TdcConst(0, 127, 0, 127, 0, 127)
    clamp_tdc = TdcConst(0, 127, 0, 40, 0, 127)
    min_guard_tdc = TdcConst(0, 127, 20, 127, 0, 127)

    arb_500k = can_calc_bittiming(500_000, F_CLK_HZ, es582_arb)
    print(
        f"ckpt arb_500k: brp={arb_500k.brp} N_tq={can_bit_time(arb_500k)} "
        f"tq={arb_500k.tq} prop={arb_500k.prop_seg} ph1={arb_500k.phase_seg1} "
        f"ph2={arb_500k.phase_seg2} sjw={arb_500k.sjw} sp={arb_500k.sample_point}"
    )

    data_4m = can_calc_bittiming(4_000_000, F_CLK_HZ, es582_data)
    en_4m, tdco_4m, sp_tc_4m, rel_4m = can_calc_tdco(data_4m, es582_tdc)
    print(
        f"ckpt data_4m: dbrp={data_4m.brp} N_tq={can_bit_time(data_4m)} "
        f"dtq={data_4m.tq} dprop={data_4m.prop_seg} dph1={data_4m.phase_seg1} "
        f"dph2={data_4m.phase_seg2} dsjw={data_4m.sjw} dsp={data_4m.sample_point} "
        f"sp_tc={sp_tc_4m} tdco={tdco_4m} tdco_ns={tdco_4m * T_CLK_NS:.1f} "
        f"rel_tdco={rel_4m} tdc_auto={en_4m}"
    )

    data_500k = can_calc_bittiming(500_000, F_CLK_HZ, es582_data)
    en_500k, tdco_500k, sp_tc_500k, rel_500k = can_calc_tdco(data_500k, es582_tdc)
    print(
        f"ckpt data_500k: dbrp={data_500k.brp} N_tq={can_bit_time(data_500k)} "
        f"dtq={data_500k.tq} dprop={data_500k.prop_seg} dph1={data_500k.phase_seg1} "
        f"dph2={data_500k.phase_seg2} dsjw={data_500k.sjw} dsp={data_500k.sample_point} "
        f"sp_tc={sp_tc_500k} tdco={tdco_500k} rel_tdco={rel_500k} tdc_auto={en_500k}"
    )

    data_1m = can_calc_bittiming(1_000_000, F_CLK_HZ, es582_data)
    en_1m_cl, tdco_1m_cl, sp_tc_1m, rel_1m_cl = can_calc_tdco(data_1m, clamp_tdc)
    print(
        f"ckpt data_1m_clamp40: dbrp={data_1m.brp} N_tq={can_bit_time(data_1m)} "
        f"dtq={data_1m.tq} dprop={data_1m.prop_seg} dph1={data_1m.phase_seg1} "
        f"dph2={data_1m.phase_seg2} dsjw={data_1m.sjw} dsp={data_1m.sample_point} "
        f"sp_tc={sp_tc_1m} tdco={tdco_1m_cl} rel_tdco={rel_1m_cl} tdc_auto={en_1m_cl}"
    )

    en_min, tdco_min_res, sp_tc_min, rel_min = can_calc_tdco(data_4m, min_guard_tdc)
    print(
        f"ckpt data_4m_tdco_min20_guard: sp_tc={sp_tc_min} tdco_min=20 "
        f"tdco={tdco_min_res} rel_tdco={rel_min} tdc_auto={en_min}"
    )

    data_5m = can_calc_bittiming(5_000_000, F_CLK_HZ, es582_data)
    en_5m, tdco_5m, sp_tc_5m, rel_5m = can_calc_tdco(data_5m, es582_tdc)
    print(
        f"ckpt data_5m: dbrp={data_5m.brp} N_tq={can_bit_time(data_5m)} "
        f"dtq={data_5m.tq} dprop={data_5m.prop_seg} dph1={data_5m.phase_seg1} "
        f"dph2={data_5m.phase_seg2} dsjw={data_5m.sjw} dsp={data_5m.sample_point} "
        f"sp_tc={sp_tc_5m} tdco={tdco_5m} tdco_ns={tdco_5m * T_CLK_NS:.1f} "
        f"rel_tdco={rel_5m} tdc_auto={en_5m}"
    )

    regimes = [
        ("R1_nominal_4mbps", 200.0, 15.0, 0.0, 4.0),
        ("R2_thermal_part_drift", 310.0, 15.0, 0.0, 4.0),
        ("R3_noisy_tdcv_ringing_lose", 200.0, 15.0, 45.0, 35.0),
    ]
    for rname, tm, tsd, tbias, tnsd in regimes:
        res = eval_regime(rname, tm, tsd, tbias, tnsd, tdco_4m, sp_tc_4m)
        print(
            f"regime {rname}: tau_loop=N({tm:.1f},{tsd:.1f}^2)ns "
            f"eps_tdcv=N({tbias:+.1f},{tnsd:.1f}^2)ns "
            f"eye=[{EYE_OPEN_NS:.1f},{EYE_CLOSE_NS:.1f}]ns"
        )
        for arm in ("A_tdc_auto", "B_no_tdc", "C_tdc_manual_fixed"):
            pm, psd, em, esd = res[arm]
            print(
                f"  {arm:18s} pass={pm:.4f}+-{psd:.4f} "
                f"mae_sp_ns={em:.2f}+-{esd:.2f}"
            )


if __name__ == "__main__":
    main()
