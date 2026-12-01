# depth-pointcloud

`cloud_pipeline.py` builds a synthetic RGB-D desk with three boxes and runs
back-project → voxel down-sample → RANSAC plane removal → DBSCAN centroids, stdlib only.
The lesson names the matching Open3D calls.

`pointvla_official_tables_toy.py`: official Li et al. arXiv 2503.07511 v1 Table 1 cells, official Figure 7 Success Rate `0/3` vs `3/3`, official Figure 8 height-adaptability cells `0/5` vs `5/5`, official `0.64`, and official Table 2 RoboTwin cells as paper figures, plus a labelled 手算 of official `2.36 − 1.72 = 0.64`. Stdlib; stdout checked by `examples/month-7/check.sh`. Official paper figures 以论文为准; DexVLA weights / GPU / UR5e / AgileX / RealSense / RoboTwin 本页未运行.
官方 Li 等人 arXiv 2503.07511 v1 的 Table 1 单元格、官方 Figure 7 成功率 `0/3` 与 `3/3`、官方 Figure 8 高度适应性单元格 `0/5` 与 `5/5`、官方 `0.64`，以及作为论文数字的官方 Table 2 RoboTwin 单元格，并带标签手算官方 `2.36 − 1.72 = 0.64`。标准库；输出由 `examples/month-7/check.sh` 核对。官方论文数字以论文为准；DexVLA 权重 / GPU / UR5e / AgileX / RealSense / RoboTwin 本页未运行。

```bash
python3 pointvla_official_tables_toy.py
```
