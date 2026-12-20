from cdsi.geometry import hierarchy_summary
from cdsi.reservoir import delayed_copy_benchmark
from cdsi.experiment import prestrain_sweep

print("Geometry:", hierarchy_summary(k=3, r=0.46, levels=8))
bench = delayed_copy_benchmark(delay=5)
print("Software reservoir delayed-copy NRMSE:", round(bench["nrmse_test"], 4))
print("Prestrain sweep columns [T, active_fraction, mean_z, active_edges]:")
print(prestrain_sweep(n=10))
