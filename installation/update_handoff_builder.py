from pathlib import Path
p=Path('installation/build_experiment_handoffs.py');s=p.read_text(encoding='utf-8')
s=s.replace("'all_models_run_sequentially_cpu':True", "'local_model_runs_sequential_cpu':True")
s=s.replace("'no_new_model_install_or_dataset_download':True", "'no_new_model_install_or_dataset_download':True,'initial_free_disk_gib_approx':207.6,'final_free_disk_gib':207.55,'minimum_free_disk_safety_threshold_gib':100")
p.write_text(s,encoding='utf-8')
