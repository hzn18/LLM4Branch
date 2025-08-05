"""
Evaluator for the function minimization example
"""
import time
import gzip
from concurrent.futures import ProcessPoolExecutor, as_completed, ThreadPoolExecutor
from pathlib import Path
import numpy as np
import pickle
import importlib.util
import sys


def load_program(program_path):
    spec = importlib.util.spec_from_file_location("score_function", program_path)
    module = importlib.util.module_from_spec(spec)

    # 加载模块到 sys.modules
    sys.modules["score_function"] = module
    spec.loader.exec_module(module)

    # 现在可以像普通导入一样访问函数了
    score_function = getattr(module, "score_function")
    return score_function

def evaluate_one(score_function, sample_file):
    try:
        with gzip.open(sample_file, "rb") as f:
            sample = pickle.load(f)

        walltime = time.perf_counter()
        proctime = time.process_time()

        sample_observation, sample_action, sample_action_set, sample_scores = sample

        variable_features = np.concatenate((sample_observation['Node'].variable_features, sample_observation['Addition'].features), axis = 1)
        scores = np.apply_along_axis(score_function, axis=1, arr = variable_features)
        action = sample_action_set[scores[sample_action_set].argmax()]

        walltime = time.perf_counter() - walltime
        proctime = time.process_time() - proctime

        return {
            "validity": True,
            "scores": 1.0 if (action == sample_action) else 0.0,
            "wall_time": walltime,
            "proc_time": proctime,
            "error_info": 0.0
        }
    except Exception as exc:
        return {
            "validity": False,
            "scores": 0.0,
            "wall_time": None,
            "proc_time": None,
            "error_info": f"generate an exception {exc}"
        }

def evaluator(program_path):

    final_result = {
        "validity": True,
        "scores": 0.0,
        "error_info": None,
        "avg_wall_time": None,
        "max_wall_time": 0.0,
        "avg_proc_time": None,
        "max_proc_time": 0.0,
    }

    sample_files = [str(path) for path in Path("/workspace/openevolve/examples/brancher/data/setcover/").glob("sample_*.pkl")]
    
    with gzip.open(sample_files[0], "rb") as f:
        sample = pickle.load(f)

    max_workers = 4  # Use CPU count or default to 4

    score_function = load_program(program_path)

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # 提交所有任务到进程池
        future_to_file = {
            executor.submit(
                evaluate_one,
                score_function,
                sample_file
            ): sample_file
            for sample_file in sample_files
        }

        # 遍历已完成的任务
        total_wall_time = 0.0
        total_proc_time = 0.0
        file_num = 0 

        for future in as_completed(future_to_file):
            sample_file = future_to_file[future]
            try:
                result = future.result()  # 获取任务结果
            except Exception as exc:
                print(f"'{sample_file.name}' generated an exception: {exc}")
                return result
            else:
                if not result["validity"]:
                    return result
                
                final_result["validity"] = final_result["validity"] and result["validity"]
                final_result["scores"] += result["scores"]
                total_wall_time += result["wall_time"]
                total_proc_time += result["proc_time"]
                final_result["max_wall_time"] = max(final_result["max_wall_time"], result["wall_time"])
                final_result["max_proc_time"] = max(final_result["max_proc_time"], result["proc_time"])
                file_num += 1

    final_result["avg_wall_time"] = total_wall_time / file_num if file_num > 0 else 0.0
    final_result["avg_proc_time"] = total_proc_time / file_num if file_num > 0 else 0.0

    return final_result

if __name__ == "__main__":
    print(evaluator("/workspace/openevolve/examples/brancher/initial_program.py"))