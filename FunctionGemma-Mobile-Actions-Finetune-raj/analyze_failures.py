import csv
from collections import Counter
import ast

file_path = '/Users/padamarajkore/Desktop/poc/Mobile-edge-gallery-1/FunctionGemma-Mobile-Actions-Finetune-raj/evaluation_results/evaluation_failures.csv'

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
except FileNotFoundError:
    print(f"Error: File not found at {file_path}")
    exit()

print(f"Total Failures: {len(rows)}")

# 1. Error Type Distribution
# names_match is 'True' or 'False' string
name_mismatches = [r for r in rows if r['names_match'] == 'False']
# args_match is 'True' or 'False' string
arg_mismatches = [r for r in rows if r['names_match'] == 'True' and r['args_match'] == 'False']

print(f"\nFailure Categories:")
print(f"- Function Name Mismatches: {len(name_mismatches)} ({len(name_mismatches)/len(rows)*100:.1f}%)")
print(f"- Argument Mismatches (Correct Name): {len(arg_mismatches)} ({len(arg_mismatches)/len(rows)*100:.1f}%)")

# 2. Top Failed Functions (Expected)
# target_names is like "['set_ringer_mode']"
expected_funcs = []
for r in rows:
    try:
        # safely evaluate the list string
        targets = ast.literal_eval(r['target_names'])
        if targets:
            expected_funcs.append(targets[0])
    except:
        expected_funcs.append(r['target_names'])

top_failed_expected = Counter(expected_funcs)
print(f"\nTop 10 Functions the Model Failed to Predict:")
for func, count in top_failed_expected.most_common(10):
    print(f"- {func}: {count}")

# 3. Top Hallucinated Functions (in Name Mismatches)
hallucinated_funcs = []
for r in name_mismatches:
    try:
        output_names = ast.literal_eval(r['output_names'])
        if output_names:
            hallucinated_funcs.append(output_names[0])
        else:
             # Fallback if output_names is empty but raw_output has something
            if '(' in r['raw_output']:
                hallucinated_funcs.append(r['raw_output'].split('(')[0].strip())
    except:
        pass

top_hallucinations = Counter(hallucinated_funcs)
print(f"\nTop 10 Incorrect Function Names Generated:")
for func, count in top_hallucinations.most_common(10):
    print(f"- {func}: {count}")

# 4. Common Argument Errors
print(f"\nSample Argument Mismatches (Correct Name, Wrong Args):")
for i, row in enumerate(arg_mismatches[:5]):
    print(f"  Query: {row['user']}")
    print(f"  Exp: {row['target_names']}") # CSV doesn't have expected args col? 'is_correct' implies check. 
    # Checking CSV sample again... raw_output is checkable.
    # The csv snippet showed: user,target_names,output_names,is_correct,names_match,args_match,raw_output
    # It doesn't show expected args directly, but we can infer or just show raw output.
    print(f"  Got: {row['raw_output']}")
    print("-" * 20)
