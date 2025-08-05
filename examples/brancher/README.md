## Installation

1. Create the virtual environment  
```
conda create -n learning-to-branch
```

2. Install the ecole
```
conda install -c conda-forge ecole=0.8.1
```

2.1. (Maybe) one mistake occurs such as : 
```
ImportError: libscip.so.8.0: cannot open shared object file: No such file or directory
```
You should create a soft link:
```
# go into the lib whose directory '/root/miniconda3' is case by case
cd /root/miniconda3/envs/learning-to-branch/lib/

# then create a soft link
ln -s libscip.so.8.1.0.0 libscip.so.8.0
```

3. Install this project 
```
git clone ...
```

## Getting Started
1. Try three branch method based on ecole
```
python tutorials/ecole
```

2. Ready to use LLM
```

```

## Problem Description

The task is to design a heuristic scoring function in Python for selecting a branching variable in a Branch and Bound algorithm.

```python
f(x, y) = sin(x) * cos(y) + sin(x*y) + (x^2 + y^2)/20
```

The global minimum is approximately at (-1.704, 0.678) with a value of -1.519.

## Variable Feature Description

| Final Index | Feature Name | Brief Description |
| :--- | :--- | :--- |
| **---** | **Part 1: NodeBipartite Features (Indices 0-18)** | **---** |
| 0 | `objective` | Coefficient of the variable in the objective function. |
| 1 | `is_type_binary` | Whether the variable is of binary type. |
| 2 | `is_type_integer` | Whether the variable is of integer type. |
| 3 | `is_type_implicit_integer` | Whether the variable is of implicit integer type. |
| 4 | `is_type_continuous` | Whether the variable is of continuous type. |
| 5 | `has_lower_bound` | Whether the variable has a specified lower bound. |
| 6 | `has_upper_bound` | Whether the variable has a specified upper bound. |
| 7 | `normed_reduced_cost` | The normalized reduced cost of the variable. |
| 8 | `solution_value` | The value of the variable in the current LP relaxation solution. |
| 9 | `solution_frac` | The fractional part of the variable in the current LP solution. |
| 10 | `is_solution_at_lower_bound`| Whether the variable's LP solution is at its lower bound. |
| 11 | `is_solution_at_upper_bound`| Whether the variable's LP solution is at its upper bound. |
| 12 | `scaled_age` | Number of LP iterations since the variable was last basic (normalized). |
| 13 | `incumbent_value` | The value of the variable in the current best integer solution (incumbent). |
| 14 | `average_incumbent_value` | Average value of the variable across all previously found feasible integer solutions. |
| 15 | `is_basis_lower` | Basis status: variable is at its lower bound. |
| 16 | `is_basis_basic` | Basis status: variable is basic. |
| 17 | `is_basis_upper` | Basis status: variable is at its upper bound. |
| 18 | `is_basis_zero` | Basis status: variable is non-basic and zero. |
| **---** | **Part 2: Khalil2016 Features (Indices 19-90)** | **---** |
| 19 | `obj_coef` | Objective function coefficient (raw value). |
| 20 | `obj_coef_pos_part` | The positive part of the objective coefficient. |
| 21 | `obj_coef_neg_part` | The negative part of the objective coefficient. |
| 22 | `n_rows` | Number of constraints the variable participates in. |
| 23 | `rows_deg_mean` | Mean of the degrees of constraints the variable is in (static). |
| 24 | `rows_deg_stddev` | Std. dev. of the degrees of constraints the variable is in (static). |
| 25 | `rows_deg_min` | Min of the degrees of constraints the variable is in (static). |
| 26 | `rows_deg_max` | Max of the degrees of constraints the variable is in (static). |
| 27 | `rows_pos_coefs_count` | Count of positive coefficients for the variable in constraints. |
| 28 | `rows_pos_coefs_mean` | Mean of positive coefficients for the variable in constraints. |
| 29 | `rows_pos_coefs_stddev`| Std. dev. of positive coefficients for the variable in constraints. |
| 30 | `rows_pos_coefs_min` | Min of positive coefficients for the variable in constraints. |
| 31 | `rows_pos_coefs_max` | Max of positive coefficients for the variable in constraints. |
| 32 | `rows_neg_coefs_count` | Count of negative coefficients for the variable in constraints. |
| 33 | `rows_neg_coefs_mean` | Mean of negative coefficients for the variable in constraints. |
| 34 | `rows_neg_coefs_stddev`| Std. dev. of negative coefficients for the variable in constraints. |
| 35 | `rows_neg_coefs_min` | Min of negative coefficients for the variable in constraints. |
| 36 | `rows_neg_coefs_max` | Max of negative coefficients for the variable in constraints. |
| 37 | `slack` | Distance from the variable's current value to the nearest integer. |
| 38 | `ceil_dist` | Distance from the variable's current value to the nearest integer greater than it. |
| 39 | `pseudocost_up` | Pseudocost for branching up. |
| 40 | `pseudocost_down` | Pseudocost for branching down. |
| 41 | `pseudocost_ratio` | Ratio of pseudocosts. |
| 42 | `pseudocost_sum` | Sum of pseudocosts. |
| 43 | `pseudocost_product` | Product of pseudocosts. |
| 44 | `n_cutoff_up` | Number of times branching up on this var led to a cutoff. |
| 45 | `n_cutoff_down` | Number of times branching down on this var led to a cutoff. |
| 46 | `n_cutoff_up_ratio` | Ratio of up-branch cutoffs to total up-branches. |
| 47 | `n_cutoff_down_ratio` | Ratio of down-branch cutoffs to total down-branches. |
| 48 | `rows_dynamic_deg_mean` | Mean of the dynamic degrees of constraints. |
| 49 | `rows_dynamic_deg_stddev`| Std. dev. of the dynamic degrees of constraints. |
| 50 | `rows_dynamic_deg_min` | Min of the dynamic degrees of constraints. |
| 51 | `rows_dynamic_deg_max` | Max of the dynamic degrees of constraints. |
| 52 | `rows_dynamic_deg_mean_ratio` | Ratio of dynamic to static mean constraint degrees. |
| 53 | `rows_dynamic_deg_min_ratio` | Ratio of dynamic to static min constraint degrees. |
| 54 | `rows_dynamic_deg_max_ratio` | Ratio of dynamic to static max constraint degrees. |
| 55 | `coef_pos_rhs_ratio_min` | Min ratio of coefficient to positive Right-Hand-Side (RHS) values. |
| 56 | `coef_pos_rhs_ratio_max` | Max ratio of coefficient to positive Right-Hand-Side (RHS) values. |
| 57 | `coef_neg_rhs_ratio_min` | Min ratio of coefficient to negative Right-Hand-Side (RHS) values. |
| 58 | `coef_neg_rhs_ratio_max` | Max ratio of coefficient to negative Right-Hand-Side (RHS) values. |
| 59 | `pos_coef_pos_coef_ratio_min` | Min ratio of a positive coefficient to sum of other positive coefficients. |
| 60 | `pos_coef_pos_coef_ratio_max` | Max ratio of a positive coefficient to sum of other positive coefficients. |
| 61 | `pos_coef_neg_coef_ratio_min` | Min ratio of a positive coefficient to sum of other negative coefficients. |
| 62 | `pos_coef_neg_coef_ratio_max` | Max ratio of a positive coefficient to sum of other negative coefficients. |
| 63 | `neg_coef_pos_coef_ratio_min` | Min ratio of a negative coefficient to sum of other positive coefficients. |
| 64 | `neg_coef_pos_coef_ratio_max` | Max ratio of a negative coefficient to sum of other positive coefficients. |
| 65 | `neg_coef_neg_coef_ratio_min` | Min ratio of a negative coefficient to sum of other negative coefficients. |
| 66 | `neg_coef_neg_coef_ratio_max` | Max ratio of a negative coefficient to sum of other negative coefficients. |
| 67 | `active_coef_weight1_count` | Active constraint stats (Weight 1: unit) - Count |
| 68 | `active_coef_weight1_sum` | Active constraint stats (Weight 1: unit) - Sum |
| 69 | `active_coef_weight1_mean`| Active constraint stats (Weight 1: unit) - Mean |
| 70 | `active_coef_weight1_stddev`| Active constraint stats (Weight 1: unit) - Std. Dev. |
| 71 | `active_coef_weight1_min` | Active constraint stats (Weight 1: unit) - Min |
| 72 | `active_coef_weight1_max` | Active constraint stats (Weight 1: unit) - Max |
| 73 | `active_coef_weight2_count` | Active constraint stats (Weight 2: 1/sum_all) - Count |
| 74 | `active_coef_weight2_sum` | Active constraint stats (Weight 2: 1/sum_all) - Sum |
| 75 | `active_coef_weight2_mean`| Active constraint stats (Weight 2: 1/sum_all) - Mean |
| 76 | `active_coef_weight2_stddev`| Active constraint stats (Weight 2: 1/sum_all) - Std. Dev. |
| 77 | `active_coef_weight2_min` | Active constraint stats (Weight 2: 1/sum_all) - Min |
| 78 | `active_coef_weight2_max` | Active constraint stats (Weight 2: 1/sum_all) - Max |
| 79 | `active_coef_weight3_count` | Active constraint stats (Weight 3: 1/sum_candidate) - Count |
| 80 | `active_coef_weight3_sum` | Active constraint stats (Weight 3: 1/sum_candidate) - Sum |
| 81 | `active_coef_weight3_mean`| Active constraint stats (Weight 3: 1/sum_candidate) - Mean |
| 82 | `active_coef_weight3_stddev`| Active constraint stats (Weight 3: 1/sum_candidate) - Std. Dev. |
| 83 | `active_coef_weight3_min` | Active constraint stats (Weight 3: 1/sum_candidate) - Min |
| 84 | `active_coef_weight3_max` | Active constraint stats (Weight 3: 1/sum_candidate) - Max |
| 85 | `active_coef_weight4_count` | Active constraint stats (Weight 4: dual_cost) - Count |
| 86 | `active_coef_weight4_sum` | Active constraint stats (Weight 4: dual_cost) - Sum |
| 87 | `active_coef_weight4_mean`| Active constraint stats (Weight 4: dual_cost) - Mean |
| 88 | `active_coef_weight4_stddev`| Active constraint stats (Weight 4: dual_cost) - Std. Dev. |
| 89 | `active_coef_weight4_min` | Active constraint stats (Weight 4: dual_cost) - Min |
| 90 | `active_coef_weight4_max` | Active constraint stats (Weight 4: dual_cost) - Max |

## Getting Started

To run this example:

```bash
cd examples/function_minimization
python ../../openevolve-run.py initial_program.py evaluator.py --config config.yaml
```

## Algorithm Evolution

### Initial Algorithm (Random Search)

The initial implementation was a simple random search that had no memory between iterations:

```python
def search_algorithm(iterations=1000, bounds=(-5, 5)):
    """
    A simple random search algorithm that often gets stuck in local minima.
    
    Args:
        iterations: Number of iterations to run
        bounds: Bounds for the search space (min, max)
        
    Returns:
        Tuple of (best_x, best_y, best_value)
    """
    # Initialize with a random point
    best_x = np.random.uniform(bounds[0], bounds[1])
    best_y = np.random.uniform(bounds[0], bounds[1])
    best_value = evaluate_function(best_x, best_y)
    
    for _ in range(iterations):
        # Simple random search
        x = np.random.uniform(bounds[0], bounds[1])
        y = np.random.uniform(bounds[0], bounds[1])
        value = evaluate_function(x, y)
        
        if value < best_value:
            best_value = value
            best_x, best_y = x, y
    
    return best_x, best_y, best_value
```

### Evolved Algorithm (Simulated Annealing)

After running OpenEvolve, it discovered a simulated annealing algorithm with a completely different approach:

```python
def search_algorithm(bounds=(-5, 5), iterations=2000, initial_temperature=100, cooling_rate=0.97, step_size_factor=0.2, step_size_increase_threshold=20):
    """
    Simulated Annealing algorithm for function minimization.
    
    Args:
        bounds: Bounds for the search space (min, max)
        iterations: Number of iterations to run
        initial_temperature: Initial temperature for the simulated annealing process
        cooling_rate: Cooling rate for the simulated annealing process
        step_size_factor: Factor to scale the initial step size by the range
        step_size_increase_threshold: Number of iterations without improvement before increasing step size

    Returns:
        Tuple of (best_x, best_y, best_value)
    """
    # Initialize
    best_x = np.random.uniform(bounds[0], bounds[1])
    best_y = np.random.uniform(bounds[0], bounds[1])
    best_value = evaluate_function(best_x, best_y)

    current_x, current_y = best_x, best_y
    current_value = best_value
    temperature = initial_temperature
    step_size = (bounds[1] - bounds[0]) * step_size_factor  # Initial step size
    min_temperature = 1e-6 # Avoid premature convergence
    no_improvement_count = 0 # Counter for tracking stagnation

    for i in range(iterations):
        # Adaptive step size and temperature control
        if i > iterations * 0.75:  # Reduce step size towards the end
            step_size *= 0.5
        if no_improvement_count > step_size_increase_threshold: # Increase step size if stuck
            step_size *= 1.1
            no_improvement_count = 0 # Reset the counter

        step_size = min(step_size, (bounds[1] - bounds[0]) * 0.5) # Limit step size

        new_x = current_x + np.random.uniform(-step_size, step_size)
        new_y = current_y + np.random.uniform(-step_size, step_size)

        # Keep the new points within the bounds
        new_x = max(bounds[0], min(new_x, bounds[1]))
        new_y = max(bounds[0], min(new_y, bounds[1]))

        new_value = evaluate_function(new_x, new_y)

        if new_value < current_value:
            # Accept the move if it's better
            current_x, current_y = new_x, new_y
            current_value = new_value
            no_improvement_count = 0  # Reset counter

            if new_value < best_value:
                # Update the best found solution
                best_x, best_y = new_x, new_y
                best_value = new_value
        else:
            # Accept with a certain probability (Simulated Annealing)
            probability = np.exp((current_value - new_value) / temperature)
            if np.random.rand() < probability:
                current_x, current_y = new_x, new_y
                current_value = new_value
                no_improvement_count = 0  # Reset counter
            else:
                no_improvement_count += 1 # Increment counter if not improving

        temperature = max(temperature * cooling_rate, min_temperature) #Cool down

    return best_x, best_y, best_value
```

## Key Improvements

Through evolutionary iterations, OpenEvolve discovered several key algorithmic concepts:

1. **Exploration via Temperature**: Simulated annealing uses a `temperature` parameter to allow uphill moves early in the search, helping escape local minima that would trap simpler methods.
    ```python
    probability = np.exp((current_value - new_value) / temperature)
    ```

2. **Adaptive Step Size**: The step size is adjusted dynamically—shrinking as the search converges and expanding if progress stalls—leading to better coverage and faster convergence.
    ```python
    if i > iterations * 0.75:  # Reduce step size towards the end
        step_size *= 0.5
    if no_improvement_count > step_size_increase_threshold: # Increase step size if stuck
        step_size *= 1.1
        no_improvement_count = 0 # Reset the counter
    ```

3. **Bounded Moves**: The algorithm ensures all candidate solutions remain within the feasible domain, avoiding wasted evaluations.
    ```python
    # Keep the new points within the bounds
    new_x = max(bounds[0], min(new_x, bounds[1]))
    new_y = max(bounds[0], min(new_y, bounds[1]))
    ```

4. **Stagnation Handling**: By counting iterations without improvement, the algorithm responds by boosting exploration when progress stalls.
    ```python
    if no_improvement_count > step_size_increase_threshold: # Increase step size if stuck
        step_size *= 1.1
        no_improvement_count = 0 # Reset the counter
    ```

## Results

The evolved algorithm shows substantial improvement in finding better solutions:

| Metric | Value |
|--------|-------|
| Value Score | 0.990 |
| Distance Score | 0.921 |
| Standard Deviation Score | 0.900 |
| Speed Score | 0.466 |
| Reliability Score | 1.000 |
| Overall Score | 0.984 |
| Combined Score | 0.922 |

The simulated annealing algorithm:
- Achieves higher quality solutions (closer to the global minimum)
- Has perfect reliability (100% success rate in completing runs)
- Maintains a good balance between performance and reliability

## How It Works

This example demonstrates key features of OpenEvolve:

- **Code Evolution**: Only the code inside the evolve blocks is modified
- **Complete Algorithm Redesign**: The system transformed a random search into a completely different algorithm
- **Automatic Discovery**: The system discovered simulated annealing without being explicitly programmed with knowledge of optimization algorithms
- **Function Renaming**: The system even recognized that the algorithm should have a more descriptive name

## Next Steps

Try modifying the config.yaml file to:
- Increase the number of iterations
- Change the LLM model configuration
- Adjust the evaluator settings to prioritize different metrics
- Try a different objective function by modifying `evaluate_function()`
