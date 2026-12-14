#!/usr/bin/env python3
"""Offline integrity and consistency verification for Experiment03 outputs."""
from __future__ import annotations
import csv, hashlib, json, re, sys
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import inchi

ROOT=Path(__file__).resolve().parents[1]
RUN=ROOT/'runs'/'celecoxib-20261214-experiment01-askcos-local'
E2=RUN/'analysis'/'experiment02';E3=RUN/'analysis'/'experiment03'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 checks={}
 manifest=json.loads((RUN/'manifest.json').read_text(encoding='utf-8'))
 origin=json.loads((RUN/'run_origin.json').read_text(encoding='utf-8'))
 checks['followon_run_and_parent_origin']=manifest['run_id']=='celecoxib-20261214-experiment01-askcos-local' and origin.get('parent_run')=='celecoxib-20261214-experiment01'
 target=json.loads((RUN/'target.json').read_text(encoding='utf-8'))
 smi=target.get('canonical_smiles') or target.get('smiles') or target.get('canonical_isomeric_smiles')
 mol=Chem.MolFromSmiles(smi)
 checks['target_structure_rdkit_parses']=mol is not None
 checks['target_inchikey_matches']=mol is not None and inchi.MolToInchiKey(mol)=='RZEKVGVHFLEQIL-UHFFFAOYSA-N'
 route=json.loads((RUN/'raw'/'aizynthfinder'/'route_reactions.json').read_text(encoding='utf-8'))
 steps=route['route_interpretation']['expanded_forward_steps']
 checks['representative_route_has_two_valid_forward_reactions']=len(steps)==2 and all('>>' in x['reaction_smiles'] and all(Chem.MolFromSmiles(p) is not None for p in x['reaction_smiles'].split('>>')) for x in steps)
 checks['representative_source_types_distinguish_literature_and_ai']=steps[0]['source_type']=='literature_expansion_of_AIz_stock_leaf' and 'AiZynthFinder' in steps[1]['source_type']
 y=json.loads((E2/'yield_model_assessment.json').read_text(encoding='utf-8'))
 checks['accepted_ai_yields_remain_null']=all(v is None for v in y['rxn_yields']['accepted_yield_percent'].values()) and all(v is None for v in y['drfp']['accepted_yield_percent'].values())
 old=json.loads((E2/'mopac'/'parsed'/'mopac_results.json').read_text(encoding='utf-8'))
 results=json.loads((E3/'mopac_best_results.json').read_text(encoding='utf-8'))['structures']
 m1=json.loads((E3/'mopac'/'retries_from_arc_bfgs'/'execution_manifest.json').read_text(encoding='utf-8'))
 m2=json.loads((E3/'mopac'/'retries2_from_arc_ef_let'/'execution_manifest.json').read_text(encoding='utf-8'))
 attempts={}
 for run in (m1,m2):
  for j in run['jobs']:attempts.setdefault(j['structure_id'],[]).append(j)
 checks['retry_count_within_limit']=all(len(v)<=2 for v in attempts.values()) and len(attempts)==6
 checks['retry_runtime_within_60_minutes']=m1['total_wall_clock_seconds']+m2['total_wall_clock_seconds']<3600
 checks['verified_executable_hash_and_no_bz_execution']=m1['executable_sha256']=='0ee4912349f32755b92808a362a4dea543dc7405e0f2f43995d3953f4e849967' and m2['verified_executable_sha256']=='0ee4912349f32755b92808a362a4dea543dc7405e0f2f43995d3953f4e849967' and all(not j['mopac_bz_used'] for j in m1['jobs']) and all(not j['mopac_bz_used'] for j in m2['jobs'])
 checks['all_launched_retries_scft_and_normal_exit']=all(j['scf_converged'] and j['job_ended_normally'] and j['exit_code']==0 for v in attempts.values() for j in v)
 checks['no_retry_claims_gnorm_target_met']=all(not r['gnorm_target_met'] and r['best_gradient_norm_kcal_mol_A']>0.1 for r in results)
 checks['best_result_records_cover_six_structures']=len(results)==6 and {r['structure_id'] for r in results}=={x['structure_id'] for x in old['results']}
 checks['hcl_not_retried_in_second_pass']='hydrogen chloride' not in {j['structure_id'] for j in m2['jobs']}
 sdf=[m for m in Chem.SDMolSupplier(str(E3/'mopac_best_arc_geometries_partial.sdf'),removeHs=False) if m]
 checks['best_partial_sdf_has_six_structures_and_explicit_gnorm_status']=len(sdf)==6 and all(m.HasProp('best_GNORM_kcal_mol_A') and m.GetProp('geometry_status').startswith('partial') for m in sdf)
 charges=list(csv.DictReader((E3/'mopac_best_atomic_charges.csv').open(encoding='utf-8',newline='')))
 checks['best_output_atomic_charges_present']=len(charges)==sum(len(m.GetAtoms()) for m in sdf)
 inv=json.loads((E3/'figure_inventory.json').read_text(encoding='utf-8'))
 checks['all_referenced_figures_present_and_hash_correct']=all((ROOT/x['path']).is_file() and sha(ROOT/x['path'])==x['sha256'] for x in inv['figures'])
 checks['original_aizynth_route_figure_present']=(ROOT/'runs'/'celecoxib-20261214-experiment01'/'raw'/'aizynthfinder'/'route_structures.png').is_file()
 candidates=list(csv.DictReader((E2/'condition_candidates_comparison.csv').open(encoding='utf-8-sig',newline='')))
 temps={x['step_id']:x for x in candidates if x['model_id']=='askcos_context_recommender' and x['rank']=='1'}
 checks['askcos_kelvin_to_celsius_conversion']=abs(float(temps['AIZ-R01-S01']['temperature_original'])-270.73196086585517)<1e-8 and abs(float(temps['AIZ-R01-S01']['temperature_c'])-(float(temps['AIZ-R01-S01']['temperature_original'])-273.15))<1e-9 and abs(float(temps['AIZ-R01-S02']['temperature_c'])-(float(temps['AIZ-R01-S02']['temperature_original'])-273.15))<1e-9
 checks['report_bundle_is_coverage_not_chemistry_claim']=json.loads((RUN/'report_bundle.json').read_text(encoding='utf-8')).get('note','').find('not chemical')>=0
 checks['solar_api_not_called_and_final_report_not_written']=manifest.get('experiment03_followup',{}).get('solar_pro4_called') is False and manifest.get('experiment03_followup',{}).get('final_report_written') is False
 out={'format':'experiment03-validation-v1','checks':checks,'all_checks_pass':all(checks.values())}
 (E3/'validation_experiment03.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf-8')
 print(json.dumps(out,indent=2,ensure_ascii=False))
 return 0 if out['all_checks_pass'] else 2
if __name__=='__main__':raise SystemExit(main())
