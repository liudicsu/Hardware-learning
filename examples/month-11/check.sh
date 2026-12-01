#!/usr/bin/env bash
# Run the Month 11 examples and compare with expected/.
# All 7 of 7 lessons (11.1–11.7); 11.1/11.2/11.3/11.5/11.6/11.7 each have a deepen toy.
# Usage: examples/month-11/check.sh        UPDATE=1 examples/month-11/check.sh
set -uo pipefail
M11="$(cd "$(dirname "$0")" && pwd)"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
export PYTHONDONTWRITEBYTECODE=1
PY="${M11_PYTHON:-python3}"
fail=0
check() {
  local name="$1"; shift
  (cd "$TMP" && "$@") > "$TMP/$name" 2>&1
  local ec=$?
  if [[ $ec -ne 0 ]]; then echo "FAIL  $name (exit $ec)"; cat "$TMP/$name"; fail=1; return; fi
  if [[ -n "${UPDATE:-}" ]]; then cp "$TMP/$name" "$M11/expected/$name"; echo "wrote $name"; return; fi
  if diff -u "$M11/expected/$name" "$TMP/$name" > "$TMP/$name.diff"; then echo "same  $name"
  else echo "DIFF  $name"; cat "$TMP/$name.diff"; fail=1; fi
}

check power_budget_toy.txt "$PY" "$M11/power-battery-emc/power_budget_toy.py"
check power_roundtrip_loss_toy.txt "$PY" "$M11/power-battery-emc/power_roundtrip_loss_toy.py"
check soc_coulomb_thermal_toy.txt "$PY" "$M11/power-battery-emc/soc_coulomb_thermal_toy.py"
check clarke_park_toy.txt "$PY" "$M11/foc-actuator-lab/clarke_park_toy.py"
check foc_current_loop_toy.txt "$PY" "$M11/foc-actuator-lab/foc_current_loop_toy.py"
check foc_dq_decoupling_toy.txt "$PY" "$M11/foc-actuator-lab/foc_dq_decoupling_toy.py"
check tactile_marker_toy.txt "$PY" "$M11/tactile-sensing/tactile_marker_toy.py"
check tactile_debias_recal_toy.txt "$PY" "$M11/tactile-sensing/tactile_debias_recal_toy.py"
check relative_traj_toy.txt "$PY" "$M11/umi-style-collection/relative_traj_toy.py"
check oxe_imbalance_toy.txt "$PY" "$M11/cross-embodiment-datasets/oxe_imbalance_toy.py"
check oxe_auge_score_toy.txt "$PY" "$M11/cross-embodiment-datasets/oxe_auge_score_toy.py"
check univla_latent_action_toy.txt "$PY" "$M11/cross-embodiment-datasets/univla_latent_action_toy.py"
check lipm_track_toy.txt "$PY" "$M11/humanoid-wbc-overview/lipm_track_toy.py"
check tactile_gate_toy.txt "$PY" "$M11/contact-rich-policies/tactile_gate_toy.py"

check floating_base_contact_toy.txt "$PY" "$M11/humanoid-wbc-overview/floating_base_contact_toy.py"
check contact_slip_residual_toy.txt "$PY" "$M11/contact-rich-policies/contact_slip_residual_toy.py"

check teleop_rtt_budget_toy.txt "$PY" "$M11/umi-style-collection/teleop_rtt_budget_toy.py"

check ground_loop_return_ir_toy.txt "$PY" "$M11/power-battery-emc/ground_loop_return_ir_toy.py"

check xvla_soft_prompt_toy.txt "$PY" "$M11/cross-embodiment-datasets/xvla_soft_prompt_toy.py"

check ntc_inrush_limiter_toy.txt "$PY" "$M11/power-battery-emc/ntc_inrush_limiter_toy.py"
check egovla_human_pretrain_retarget_toy.txt "$PY" "$M11/umi-style-collection/egovla_human_pretrain_retarget_toy.py"

check navila_midlevel_locomotion_toy.txt "$PY" "$M11/humanoid-wbc-overview/navila_midlevel_locomotion_toy.py"
check fdvla_force_distill_toy.txt "$PY" "$M11/contact-rich-policies/fdvla_force_distill_toy.py"

check 3dcal_table_ii_probing_toy.txt "$PY" "$M11/tactile-sensing/3dcal_table_ii_probing_toy.py"

exit $fail
