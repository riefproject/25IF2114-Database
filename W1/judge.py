import difflib
import glob
import os
from itertools import zip_longest

# 1. Tentukan folder tempat semua file berada
JUDGE_DIR = "/content/drive/MyDrive/Smt3/P1/judge/"

# 2. Find and sort all expected files
expected_files_path = os.path.join(JUDGE_DIR, 'expected_*.txt')
def get_tc_number(filename):
    try: return int(os.path.basename(filename).split('_')[-1].split('.')[0])
    except (IndexError, ValueError): return -1
expected_files = sorted(glob.glob(expected_files_path), key=get_tc_number)

# 3. Initialize result collectors
passed_cases = []
failed_cases = []

if not expected_files:
    print(f"No 'expected_*.txt' files found in {JUDGE_DIR}")
else:
    for expected_filename in expected_files:
        test_case_num = get_tc_number(expected_filename)
        actual_filename = os.path.join(JUDGE_DIR, f'actual_{test_case_num}.txt')
        
        if not os.path.exists(actual_filename):
            failed_cases.append({"id": test_case_num, "reason": f"File '{os.path.basename(actual_filename)}' not found."})
            continue

        with open(expected_filename) as f: expected_lines = f.readlines()
        with open(actual_filename) as f: actual_lines = f.readlines()
            
        first_difference = None
        for i, (expected, actual) in enumerate(zip_longest(expected_lines, actual_lines)):
            if expected != actual:
                first_difference = {
                    "line_num": i + 1,
                    "expected": expected.strip() if expected is not None else "[END OF FILE]",
                    "actual": actual.strip() if actual is not None else "[END OF FILE]"
                }
                break
        
        if first_difference is None:
            passed_cases.append(str(test_case_num))
        else:
            failed_cases.append({"id": test_case_num, "diff_details": first_difference})

# 4. Print the formatted summary
print("="*50)
print("JUDGE FINISHED")
print("="*50)

if passed_cases:
    print(f"✅ ACCEPTED: Test Case #{', '.join(passed_cases)}")

if failed_cases:
    print("\n--- ❌ FAILED TEST CASES ---")
    for failure in failed_cases:
        print(f"\n[ Test Case #{failure['id']}: WRONG ANSWER ]")
        if "reason" in failure:
            print(f"  Reason: {failure['reason']}")
        else:
            diff = failure['diff_details']
            print(f"  First difference at line {diff['line_num']}:")
            print(f"    - Expected: \"{diff['expected']}\"")
            print(f"    + Actual  : \"{diff['actual']}\"")

print("\n" + "="*50)
total_cases = len(passed_cases) + len(failed_cases)
print(f"Summary: {len(passed_cases)}/{total_cases} ACCEPTED, {len(failed_cases)} FAILED.")
print("="*50)