#!/usr/bin/env bash
# Run the Month 5 enrichment toys and compare with expected/.
# Legacy joint_freq / lqr_sim / etc. stay under tools/sim/reproduce.sh.
# Usage: examples/month-5/check.sh        UPDATE=1 examples/month-5/check.sh
set -uo pipefail
M5="$(cd "$(dirname "$0")" && pwd)"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
export PYTHONDONTWRITEBYTECODE=1
PY="${M5_PYTHON:-python3}"
fail=0
check() {
  local name="$1"; shift
  (cd "$TMP" && "$@") > "$TMP/$name" 2>&1
  local ec=$?
  if [[ $ec -ne 0 ]]; then echo "FAIL  $name (exit $ec)"; cat "$TMP/$name"; fail=1; return; fi
  if [[ -n "${UPDATE:-}" ]]; then cp "$TMP/$name" "$M5/expected/$name"; echo "wrote $name"; return; fi
  if diff -u "$M5/expected/$name" "$TMP/$name" > "$TMP/$name.diff"; then echo "same  $name"
  else echo "DIFF  $name"; cat "$TMP/$name.diff"; fail=1; fi
}

check sysid_pe_compare_toy.txt "$PY" "$M5/control-modelling/sysid_pe_compare_toy.py"
check smith_predictor_delay_toy.txt "$PY" "$M5/control-modelling/smith_predictor_delay_toy.py"
check computed_torque_inverse_dynamics_toy.txt "$PY" "$M5/control-modelling/computed_torque_inverse_dynamics_toy.py"
check lqr_model_error_toy.txt "$PY" "$M5/state-space-lqr/lqr_model_error_toy.py"
check discrete_lqr_zoh_toy.txt "$PY" "$M5/state-space-lqr/discrete_lqr_zoh_toy.py"

check stereo_depth_sigma_toy.txt "$PY" "$M5/camera-calibration/stereo_depth_sigma_toy.py"
check eight_point_essential_toy.txt "$PY" "$M5/camera-calibration/eight_point_essential_toy.py"

check quat_vs_euler_gimbal_toy.txt "$PY" "$M5/kinematics-ik/quat_vs_euler_gimbal_toy.py"
check manipulability_yoshikawa_toy.txt "$PY" "$M5/kinematics-ik/manipulability_yoshikawa_toy.py"
check poe_vs_dh_fk_toy.txt "$PY" "$M5/kinematics-ik/poe_vs_dh_fk_toy.py"
check redundant_ik_nullspace_toy.txt "$PY" "$M5/kinematics-ik/redundant_ik_nullspace_toy.py"

check scurve_jerk_limit_toy.txt "$PY" "$M5/moveit-pick-place/scurve_jerk_limit_toy.py"
check pilz_lin_vs_ptp_path_toy.txt "$PY" "$M5/moveit-pick-place/pilz_lin_vs_ptp_path_toy.py"

check rolling_vs_global_shutter_toy.txt "$PY" "$M5/camera-calibration/rolling_vs_global_shutter_toy.py"
check opencv_stereo_matcher_defaults_toy.txt "$PY" "$M5/camera-calibration/opencv_stereo_matcher_defaults_toy.py"

check lqg_kalman_lqr_separation_toy.txt "$PY" "$M5/state-space-lqr/lqg_kalman_lqr_separation_toy.py"
check ce295_building_thermal_observability_toy.txt "$PY" "$M5/state-space-lqr/ce295_building_thermal_observability_toy.py"
check nyquist_stability_criterion_toy.txt "$PY" "$M5/control-modelling/nyquist_stability_criterion_toy.py"
check sysid_model_order_selection_toy.txt "$PY" "$M5/control-modelling/sysid_model_order_selection_toy.py"

exit $fail
