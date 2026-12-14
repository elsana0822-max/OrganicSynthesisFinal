import json
from pathlib import Path
import matplotlib.pyplot as plt
RUN=Path(r"C:\OrganicSynthesisWorkspace\repositories\OrganicSynthesisFinal\runs\celecoxib-20261214-experiment01-askcos-local")
OUT=RUN/'analysis'/'experiment05'; metrics=json.loads((OUT/'drfp_rf_metrics.json').read_text(encoding='utf-8')); audit=json.loads((OUT/'uspto_yield_audit.json').read_text(encoding='utf-8')); domain=json.loads((OUT/'drfp_domain_summary.json').read_text(encoding='utf-8'))
plt.rcParams.update({'font.size':10,'figure.dpi':150})
fig,ax=plt.subplots(figsize=(7.4,4.4)); labels=['MAE','RMSE']; model=[metrics['test']['MAE_percentage_points'],metrics['test']['RMSE_percentage_points']]; base=[metrics['baseline_test']['MAE_percentage_points'],metrics['baseline_test']['RMSE_percentage_points']]; x=[0,1]; w=.34
ax.bar([i-w/2 for i in x],model,w,label='DRFP + RandomForest'); ax.bar([i+w/2 for i in x],base,w,label='Train-mean baseline'); ax.set_xticks(x,labels); ax.set_ylabel('Error (yield percentage points)'); ax.set_title('Exploratory holdout: train split only, seed 42'); ax.legend(frameon=False); ax.text(.02,.96,f"DRFP RF R²={metrics['test']['R2']:.3f}; baseline R²={metrics['baseline_test']['R2']:.3f}\nOfficial splits leak identical reactions/labels; not used for this test",transform=ax.transAxes,va='top',fontsize=8); fig.tight_layout(); fig.savefig(OUT/'drfp_holdout_vs_baseline.png',bbox_inches='tight'); plt.close(fig)
fig,axes=plt.subplots(1,2,figsize=(7.4,3.8)); counts=audit['class_screens']; axes[0].bar(['Claisen-like','Pyrazole-like'],[counts['claisen']['train'],counts['pyrazole_cyclocondensation']['train']],color=['#4378bf','#bb6c4a']); axes[0].set_ylabel('Train split candidate rows'); axes[0].set_title('Coarse SMARTS coverage');
sims=domain['target_domain']; axes[1].bar(['S01','S02'],[sims['S01']['max_similarity'],sims['S02']['max_similarity']],color=['#4378bf','#bb6c4a']); axes[1].set_ylim(0,1); axes[1].set_ylabel('Maximum DRFP Tanimoto'); axes[1].set_title('Target nearest-neighbor similarity');
fig.suptitle('Target domain support (not yield predictions)'); fig.tight_layout(); fig.savefig(OUT/'drfp_domain_support.png',bbox_inches='tight'); plt.close(fig)
print('created',OUT/'drfp_holdout_vs_baseline.png',OUT/'drfp_domain_support.png')
