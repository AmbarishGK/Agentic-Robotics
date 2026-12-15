# Results

Mean +- std across runs (each run itself averages its seeds). 'rollout sets used' counts (policy, seed) evaluations paid for while tuning, a measure of cost.

## toy_arm/source/test/seeds+2000000

| run | n runs | error start | error end | fails start | fails end | weights changed | edits kept | rollout sets used |
|---|---|---|---|---|---|---|---|---|
| auto | 10 | 0.031 +- 0.001 | 0.119 +- 0.003 | 1.788 +- 0.280 | 176.162 +- 9.321 | 0.00% | 1.3 | 92 |
| finetune | 10 | 0.031 +- 0.001 | 0.126 +- 0.003 | 1.788 +- 0.280 | 180.075 +- 6.597 | 100.00% | 1.0 | 32 |
| random_gate | 10 | 0.031 +- 0.001 | 0.067 +- 0.018 | 1.788 +- 0.280 | 38.000 +- 28.495 | 2.22% | 4.2 | 344 |
| random | 10 | 0.031 +- 0.001 | 0.072 +- 0.020 | 1.788 +- 0.280 | 47.237 +- 41.960 | 2.62% | 4.8 | 264 |
| random_weak | 10 | 0.031 +- 0.001 | 0.080 +- 0.019 | 1.788 +- 0.280 | 64.475 +- 44.054 | 5.44% | 12.7 | 264 |
| v1_bestof | 10 | 0.031 +- 0.001 | 0.135 +- 0.000 | 1.788 +- 0.280 | 226.463 +- 3.147 | 0.00% | 3.0 | 92 |
| v1 | 10 | 0.031 +- 0.001 | 0.135 +- 0.000 | 1.788 +- 0.280 | 226.400 +- 3.270 | 0.00% | 5.0 | 88 |
| v2 | 10 | 0.031 +- 0.001 | 0.125 +- 0.002 | 1.788 +- 0.280 | 169.150 +- 4.886 | 0.00% | 3.0 | 116 |
| v2_search | 10 | 0.031 +- 0.001 | 0.125 +- 0.002 | 1.788 +- 0.280 | 168.575 +- 4.678 | 0.00% | 3.0 | 144 |

![toy_arm/source/test/seeds+2000000](toy_arm_source_test_seeds_2000000.png)

## toy_arm/target/test/seeds+2000000

| run | n runs | error start | error end | fails start | fails end | weights changed | edits kept | rollout sets used |
|---|---|---|---|---|---|---|---|---|
| auto | 10 | 0.161 +- 0.001 | 0.070 +- 0.005 | 209.887 +- 2.870 | 39.225 +- 6.321 | 0.00% | 1.3 | 92 |
| finetune | 10 | 0.161 +- 0.001 | 0.066 +- 0.002 | 209.887 +- 2.870 | 38.612 +- 3.040 | 100.00% | 1.0 | 32 |
| random_gate | 10 | 0.161 +- 0.001 | 0.136 +- 0.010 | 209.887 +- 2.870 | 149.750 +- 18.530 | 2.22% | 4.2 | 344 |
| random | 10 | 0.161 +- 0.001 | 0.136 +- 0.009 | 209.887 +- 2.870 | 144.800 +- 18.737 | 2.62% | 4.8 | 264 |
| random_weak | 10 | 0.161 +- 0.001 | 0.134 +- 0.008 | 209.887 +- 2.870 | 141.912 +- 17.528 | 5.44% | 12.7 | 264 |
| v1_bestof | 10 | 0.161 +- 0.001 | 0.039 +- 0.001 | 209.887 +- 2.870 | 5.487 +- 0.456 | 0.00% | 3.0 | 92 |
| v1 | 10 | 0.161 +- 0.001 | 0.039 +- 0.001 | 209.887 +- 2.870 | 5.475 +- 0.457 | 0.00% | 5.0 | 88 |
| v2 | 10 | 0.161 +- 0.001 | 0.040 +- 0.003 | 209.887 +- 2.870 | 6.388 +- 1.295 | 0.00% | 3.0 | 116 |
| v2_search | 10 | 0.161 +- 0.001 | 0.038 +- 0.004 | 209.887 +- 2.870 | 6.713 +- 0.947 | 0.00% | 3.0 | 144 |

![toy_arm/target/test/seeds+2000000](toy_arm_target_test_seeds_2000000.png)

## toy_arm/target_sim2/test/seeds+2000000

| run | n runs | error start | error end | fails start | fails end | weights changed | edits kept | rollout sets used |
|---|---|---|---|---|---|---|---|---|
| auto | 10 | 0.194 +- 0.001 | 0.116 +- 0.009 | 226.287 +- 2.745 | 114.500 +- 26.075 | 0.00% | 1.3 | 92 |
| finetune | 10 | 0.194 +- 0.001 | 0.124 +- 0.002 | 226.287 +- 2.745 | 134.150 +- 3.381 | 100.00% | 1.0 | 32 |
| random_gate | 10 | 0.194 +- 0.001 | 0.169 +- 0.010 | 226.287 +- 2.745 | 190.600 +- 12.143 | 2.22% | 4.2 | 344 |
| random | 10 | 0.194 +- 0.001 | 0.167 +- 0.010 | 226.287 +- 2.745 | 185.312 +- 14.074 | 2.62% | 4.8 | 264 |
| random_weak | 10 | 0.194 +- 0.001 | 0.165 +- 0.010 | 226.287 +- 2.745 | 183.238 +- 13.482 | 5.44% | 12.7 | 264 |
| v1_bestof | 10 | 0.194 +- 0.001 | 0.076 +- 0.001 | 226.287 +- 2.745 | 33.125 +- 1.354 | 0.00% | 3.0 | 92 |
| v1 | 10 | 0.194 +- 0.001 | 0.077 +- 0.001 | 226.287 +- 2.745 | 34.913 +- 1.505 | 0.00% | 5.0 | 88 |
| v2 | 10 | 0.194 +- 0.001 | 0.075 +- 0.002 | 226.287 +- 2.745 | 33.562 +- 3.456 | 0.00% | 3.0 | 116 |
| v2_search | 10 | 0.194 +- 0.001 | 0.074 +- 0.002 | 226.287 +- 2.745 | 28.837 +- 3.680 | 0.00% | 3.0 | 144 |

![toy_arm/target_sim2/test/seeds+2000000](toy_arm_target_sim2_test_seeds_2000000.png)

# Every claim, per run

## auto (results/compare_toy/auto_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=0 | fit_residual_units | 0.163 | 0.068 | +0.0945 | 0.0036 | yes |  |
| scale_output:k=4.0 | scale_output | 0.068 | 0.043 | +0.0251 | 0.0039 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.080 -> 0.096) |

## auto (results/compare_toy/auto_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=1 | fit_residual_units | 0.160 | 0.069 | +0.0915 | 0.0034 | yes |  |
| scale_output:k=2.0 | scale_output | 0.069 | 0.051 | +0.0180 | 0.0018 | yes |  |

## auto (results/compare_toy/auto_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=2 | fit_residual_units | 0.164 | 0.067 | +0.0975 | 0.0039 | yes |  |
| scale_output:k=3.0 | scale_output | 0.067 | 0.035 | +0.0315 | 0.0020 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.075 -> 0.099) |

## auto (results/compare_toy/auto_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=3 | fit_residual_units | 0.161 | 0.071 | +0.0906 | 0.0040 | yes |  |
| scale_output:k=4.0 | scale_output | 0.071 | 0.048 | +0.0230 | 0.0025 | yes |  |

## auto (results/compare_toy/auto_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=4 | fit_residual_units | 0.164 | 0.068 | +0.0955 | 0.0032 | yes |  |
| scale_output:k=3.0 | scale_output | 0.068 | 0.039 | +0.0297 | 0.0040 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.073 -> 0.082) |

## auto (results/compare_toy/auto_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=5 | fit_residual_units | 0.161 | 0.063 | +0.0981 | 0.0028 | yes |  |
| scale_output:k=3.0 | scale_output | 0.063 | 0.041 | +0.0221 | 0.0021 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.075 -> 0.087) |

## auto (results/compare_toy/auto_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=6 | fit_residual_units | 0.163 | 0.065 | +0.0972 | 0.0032 | yes |  |
| scale_output:k=4.0 | scale_output | 0.065 | 0.036 | +0.0291 | 0.0040 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.080 -> 0.097) |

## auto (results/compare_toy/auto_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=7 | fit_residual_units | 0.162 | 0.067 | +0.0950 | 0.0045 | yes |  |
| scale_output:k=3.0 | scale_output | 0.067 | 0.050 | +0.0173 | 0.0041 | yes |  |

## auto (results/compare_toy/auto_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=8 | fit_residual_units | 0.162 | 0.065 | +0.0976 | 0.0017 | yes |  |
| scale_output:k=4.0 | scale_output | 0.065 | 0.037 | +0.0279 | 0.0023 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.077 -> 0.099) |

## auto (results/compare_toy/auto_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=9 | fit_residual_units | 0.161 | 0.069 | +0.0922 | 0.0013 | yes |  |
| scale_output:k=4.0 | scale_output | 0.069 | 0.044 | +0.0246 | 0.0029 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.092 -> 0.098) |

## finetune (results/compare_toy/finetune_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=0 | finetune_teacher | 0.163 | 0.075 | +0.0876 | 0.0038 | yes |  |

## finetune (results/compare_toy/finetune_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=1 | finetune_teacher | 0.160 | 0.071 | +0.0895 | 0.0027 | yes |  |

## finetune (results/compare_toy/finetune_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=2 | finetune_teacher | 0.164 | 0.072 | +0.0925 | 0.0054 | yes |  |

## finetune (results/compare_toy/finetune_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=3 | finetune_teacher | 0.161 | 0.073 | +0.0884 | 0.0043 | yes |  |

## finetune (results/compare_toy/finetune_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=4 | finetune_teacher | 0.164 | 0.076 | +0.0878 | 0.0033 | yes |  |

## finetune (results/compare_toy/finetune_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=5 | finetune_teacher | 0.161 | 0.071 | +0.0897 | 0.0031 | yes |  |

## finetune (results/compare_toy/finetune_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=6 | finetune_teacher | 0.163 | 0.077 | +0.0851 | 0.0034 | yes |  |

## finetune (results/compare_toy/finetune_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=7 | finetune_teacher | 0.162 | 0.073 | +0.0887 | 0.0047 | yes |  |

## finetune (results/compare_toy/finetune_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=8 | finetune_teacher | 0.162 | 0.076 | +0.0866 | 0.0023 | yes |  |

## finetune (results/compare_toy/finetune_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=9 | finetune_teacher | 0.161 | 0.071 | +0.0901 | 0.0025 | yes |  |

## random_gate (results/compare_toy/random_gate_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.163 | 0.188 | -0.0253 | 0.0029 | no | guard metric 'fails' got worse (29.125 -> 29.750) |
| rand1 | scale_param | 0.163 | 0.171 | -0.0081 | 0.0005 | no | got worse |
| rand2 | scale_param | 0.163 | 0.165 | -0.0024 | 0.0008 | no | guard metric 'fails' got worse (29.125 -> 29.750) |
| rand3 | scale_param | 0.163 | 0.164 | -0.0017 | 0.0001 | no | got worse |
| rand4 | scale_param | 0.163 | 0.163 | -0.0000 | 0.0000 | no | got worse |
| rand5 | scale_param | 0.163 | 0.170 | -0.0071 | 0.0013 | no | got worse |
| rand6 | scale_param | 0.163 | 0.163 | -0.0000 | 0.0000 | no | got worse |
| rand7 | scale_param | 0.163 | 0.161 | +0.0022 | 0.0002 | yes |  |
| rand8 | scale_param | 0.161 | 0.160 | +0.0008 | 0.0000 | no | gain not larger than noise |
| rand9 | scale_param | 0.161 | 0.160 | +0.0003 | 0.0000 | no | gain not larger than noise |
| rand10 | scale_param | 0.161 | 0.158 | +0.0025 | 0.0002 | yes |  |
| rand11 | scale_param | 0.158 | 0.159 | -0.0014 | 0.0002 | no | guard metric 'fails' got worse (27.750 -> 28.125) |
| rand12 | scale_param | 0.158 | 0.158 | -0.0004 | 0.0000 | no | guard metric 'fails' got worse (27.750 -> 27.875) |
| rand13 | scale_param | 0.158 | 0.158 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand14 | scale_param | 0.158 | 0.158 | -0.0000 | 0.0000 | no | got worse |
| rand15 | scale_param | 0.158 | 0.169 | -0.0105 | 0.0033 | no | guard metric 'fails' got worse (27.750 -> 28.625) |
| rand16 | scale_param | 0.158 | 0.148 | +0.0098 | 0.0006 | yes |  |
| rand17 | scale_param | 0.148 | 0.172 | -0.0236 | 0.0007 | no | guard metric 'fails' got worse (25.000 -> 26.500) |
| rand18 | scale_param | 0.148 | 0.148 | -0.0000 | 0.0000 | no | got worse |
| rand19 | scale_param | 0.148 | 0.150 | -0.0013 | 0.0001 | no | guard metric 'fails' got worse (25.000 -> 25.500) |
| rand20 | scale_param | 0.148 | 0.148 | +0.0005 | 0.0001 | no | gain not larger than noise |
| rand21 | scale_param | 0.148 | 0.148 | +0.0004 | 0.0001 | no | gain not larger than noise |
| rand22 | scale_param | 0.148 | 0.166 | -0.0174 | 0.0005 | no | guard metric 'fails' got worse (25.000 -> 29.000) |
| rand23 | scale_param | 0.148 | 0.155 | -0.0069 | 0.0002 | no | guard metric 'fails' got worse (25.000 -> 26.500) |
| rand24 | scale_param | 0.148 | 0.148 | +0.0002 | 0.0001 | no | gain not larger than noise |
| rand25 | scale_param | 0.148 | 0.148 | -0.0001 | 0.0000 | no | got worse |
| rand26 | scale_param | 0.148 | 0.147 | +0.0010 | 0.0003 | no | guard metric 'fails' got worse (25.000 -> 25.125) |
| rand27 | scale_param | 0.148 | 0.135 | +0.0128 | 0.0008 | yes |  |
| rand28 | scale_param | 0.135 | 0.136 | -0.0001 | 0.0034 | no | got worse |
| rand29 | scale_param | 0.135 | 0.128 | +0.0075 | 0.0014 | yes |  |

## random_gate (results/compare_toy/random_gate_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.160 | 0.160 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand1 | scale_param | 0.160 | 0.162 | -0.0015 | 0.0002 | no | guard metric 'fails' got worse (28.375 -> 28.750) |
| rand2 | scale_param | 0.160 | 0.160 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand3 | scale_param | 0.160 | 0.161 | -0.0003 | 0.0003 | no | got worse |
| rand4 | scale_param | 0.160 | 0.158 | +0.0027 | 0.0001 | yes |  |
| rand5 | scale_param | 0.158 | 0.156 | +0.0019 | 0.0001 | no | gain not larger than noise |
| rand6 | scale_param | 0.158 | 0.178 | -0.0208 | 0.0006 | no | guard metric 'fails' got worse (27.625 -> 31.875) |
| rand7 | scale_param | 0.158 | 0.157 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand8 | scale_param | 0.158 | 0.186 | -0.0286 | 0.0018 | no | guard metric 'fails' got worse (27.625 -> 29.500) |
| rand9 | scale_param | 0.158 | 0.250 | -0.0925 | 0.0019 | no | guard metric 'fails' got worse (27.625 -> 32.625) |
| rand10 | scale_param | 0.158 | 0.161 | -0.0032 | 0.0002 | no | guard metric 'fails' got worse (27.625 -> 28.500) |
| rand11 | scale_param | 0.158 | 0.158 | -0.0000 | 0.0000 | no | got worse |
| rand12 | scale_param | 0.158 | 0.160 | -0.0019 | 0.0002 | no | guard metric 'fails' got worse (27.625 -> 28.375) |
| rand13 | scale_param | 0.158 | 0.156 | +0.0017 | 0.0004 | no | guard metric 'fails' got worse (27.625 -> 28.250) |
| rand14 | scale_param | 0.158 | 0.193 | -0.0352 | 0.0011 | no | guard metric 'fails' got worse (27.625 -> 33.750) |
| rand15 | scale_param | 0.158 | 0.158 | -0.0000 | 0.0000 | no | got worse |
| rand16 | scale_param | 0.158 | 0.159 | -0.0012 | 0.0001 | no | guard metric 'fails' got worse (27.625 -> 27.875) |
| rand17 | scale_param | 0.158 | 0.159 | -0.0019 | 0.0001 | no | guard metric 'fails' got worse (27.625 -> 28.125) |
| rand18 | scale_param | 0.158 | 0.158 | -0.0000 | 0.0000 | no | got worse |
| rand19 | scale_param | 0.158 | 0.343 | -0.1856 | 0.0039 | no | guard metric 'fails' got worse (27.625 -> 36.875) |
| rand20 | scale_param | 0.158 | 0.158 | -0.0002 | 0.0000 | no | got worse |
| rand21 | scale_param | 0.158 | 0.156 | +0.0016 | 0.0001 | no | gain not larger than noise |
| rand22 | scale_param | 0.158 | 0.158 | -0.0000 | 0.0000 | no | got worse |
| rand23 | scale_param | 0.158 | 0.160 | -0.0022 | 0.0002 | no | guard metric 'fails' got worse (27.625 -> 28.375) |
| rand24 | scale_param | 0.158 | 0.159 | -0.0011 | 0.0002 | no | guard metric 'fails' got worse (27.625 -> 28.000) |
| rand25 | scale_param | 0.158 | 0.156 | +0.0016 | 0.0002 | no | gain not larger than noise |
| rand26 | scale_param | 0.158 | 0.145 | +0.0123 | 0.0009 | yes |  |
| rand27 | scale_param | 0.145 | 0.145 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand28 | scale_param | 0.145 | 0.149 | -0.0037 | 0.0004 | no | guard metric 'fails' got worse (24.125 -> 25.250) |
| rand29 | scale_param | 0.145 | 0.147 | -0.0016 | 0.0002 | no | guard metric 'fails' got worse (24.125 -> 24.375) |

## random_gate (results/compare_toy/random_gate_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.164 | 0.242 | -0.0784 | 0.0015 | no | guard metric 'fails' got worse (28.875 -> 33.375) |
| rand1 | scale_param | 0.164 | 0.163 | +0.0014 | 0.0001 | no | gain not larger than noise |
| rand2 | scale_param | 0.164 | 0.163 | +0.0010 | 0.0000 | no | gain not larger than noise |
| rand3 | scale_param | 0.164 | 0.353 | -0.1890 | 0.0028 | no | guard metric 'fails' got worse (28.875 -> 37.875) |
| rand4 | scale_param | 0.164 | 0.164 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand5 | scale_param | 0.164 | 0.163 | +0.0014 | 0.0001 | no | gain not larger than noise |
| rand6 | scale_param | 0.164 | 0.176 | -0.0120 | 0.0002 | no | guard metric 'fails' got worse (28.875 -> 31.625) |
| rand7 | scale_param | 0.164 | 0.157 | +0.0070 | 0.0002 | yes |  |
| rand8 | scale_param | 0.157 | 0.149 | +0.0080 | 0.0005 | yes |  |
| rand9 | scale_param | 0.149 | 0.149 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand10 | scale_param | 0.149 | 0.149 | -0.0000 | 0.0000 | no | got worse |
| rand11 | scale_param | 0.149 | 0.151 | -0.0017 | 0.0002 | no | guard metric 'fails' got worse (25.750 -> 26.250) |
| rand12 | scale_param | 0.149 | 0.136 | +0.0132 | 0.0005 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.153 -> 0.165) |
| rand13 | scale_param | 0.149 | 0.150 | -0.0011 | 0.0000 | no | guard metric 'fails' got worse (25.750 -> 26.000) |
| rand14 | scale_param | 0.149 | 0.131 | +0.0176 | 0.0005 | yes |  |
| rand15 | scale_param | 0.131 | 0.125 | +0.0061 | 0.0007 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.140 -> 0.156) |
| rand16 | scale_param | 0.131 | 0.131 | -0.0000 | 0.0000 | no | got worse |
| rand17 | scale_param | 0.131 | 0.131 | +0.0009 | 0.0001 | no | gain not larger than noise |
| rand18 | scale_param | 0.131 | 0.131 | -0.0000 | 0.0000 | no | got worse |
| rand19 | scale_param | 0.131 | 0.131 | -0.0000 | 0.0000 | no | got worse |
| rand20 | scale_param | 0.131 | 0.131 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand21 | scale_param | 0.131 | 0.131 | -0.0000 | 0.0000 | no | got worse |
| rand22 | scale_param | 0.131 | 0.133 | -0.0013 | 0.0001 | no | guard metric 'fails' got worse (21.750 -> 22.000) |
| rand23 | scale_param | 0.131 | 0.130 | +0.0011 | 0.0002 | no | gain not larger than noise |
| rand24 | scale_param | 0.131 | 0.133 | -0.0014 | 0.0009 | no | got worse |
| rand25 | scale_param | 0.131 | 0.131 | +0.0006 | 0.0000 | no | gain not larger than noise |
| rand26 | scale_param | 0.131 | 0.142 | -0.0109 | 0.0005 | no | guard metric 'fails' got worse (21.750 -> 24.250) |
| rand27 | scale_param | 0.131 | 0.131 | -0.0000 | 0.0000 | no | got worse |
| rand28 | scale_param | 0.131 | 0.133 | -0.0013 | 0.0002 | no | guard metric 'fails' got worse (21.750 -> 22.125) |
| rand29 | scale_param | 0.131 | 0.125 | +0.0067 | 0.0004 | yes |  |

## random_gate (results/compare_toy/random_gate_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.161 | 0.147 | +0.0141 | 0.0007 | yes |  |
| rand1 | scale_param | 0.147 | 0.147 | -0.0000 | 0.0000 | no | got worse |
| rand2 | scale_param | 0.147 | 0.147 | +0.0004 | 0.0000 | no | gain not larger than noise |
| rand3 | scale_param | 0.147 | 0.147 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand4 | scale_param | 0.147 | 0.145 | +0.0022 | 0.0004 | yes |  |
| rand5 | scale_param | 0.145 | 0.145 | -0.0000 | 0.0000 | no | got worse |
| rand6 | scale_param | 0.145 | 0.145 | -0.0001 | 0.0000 | no | got worse |
| rand7 | scale_param | 0.145 | 0.145 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand8 | scale_param | 0.145 | 0.150 | -0.0052 | 0.0003 | no | guard metric 'fails' got worse (24.625 -> 25.750) |
| rand9 | scale_param | 0.145 | 0.142 | +0.0035 | 0.0002 | yes |  |
| rand10 | scale_param | 0.142 | 0.133 | +0.0083 | 0.0029 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.143 -> 0.151) |
| rand11 | scale_param | 0.142 | 0.198 | -0.0566 | 0.0027 | no | guard metric 'fails' got worse (23.750 -> 26.750) |
| rand12 | scale_param | 0.142 | 0.139 | +0.0029 | 0.0002 | yes |  |
| rand13 | scale_param | 0.139 | 0.140 | -0.0014 | 0.0001 | no | guard metric 'fails' got worse (23.125 -> 23.500) |
| rand14 | scale_param | 0.139 | 0.140 | -0.0013 | 0.0001 | no | guard metric 'fails' got worse (23.125 -> 23.250) |
| rand15 | scale_param | 0.139 | 0.121 | +0.0181 | 0.0026 | yes |  |
| rand16 | scale_param | 0.121 | 0.121 | -0.0005 | 0.0001 | no | got worse |
| rand17 | scale_param | 0.121 | 0.119 | +0.0015 | 0.0011 | no | gain not larger than noise |
| rand18 | scale_param | 0.121 | 0.121 | -0.0001 | 0.0000 | no | got worse |
| rand19 | scale_param | 0.121 | 0.121 | -0.0002 | 0.0001 | no | got worse |
| rand20 | scale_param | 0.121 | 0.121 | -0.0000 | 0.0000 | no | got worse |
| rand21 | scale_param | 0.121 | 0.120 | +0.0010 | 0.0002 | no | gain not larger than noise |
| rand22 | scale_param | 0.121 | 0.119 | +0.0018 | 0.0026 | no | gain not larger than noise |
| rand23 | scale_param | 0.121 | 0.124 | -0.0036 | 0.0013 | no | guard metric 'fails' got worse (20.250 -> 21.000) |
| rand24 | scale_param | 0.121 | 0.121 | -0.0001 | 0.0001 | no | got worse |
| rand25 | scale_param | 0.121 | 0.247 | -0.1263 | 0.0058 | no | guard metric 'fails' got worse (20.250 -> 26.750) |
| rand26 | scale_param | 0.121 | 0.121 | -0.0007 | 0.0008 | no | guard metric 'fails' got worse (20.250 -> 20.500) |
| rand27 | scale_param | 0.121 | 0.122 | -0.0015 | 0.0004 | no | got worse |
| rand28 | scale_param | 0.121 | 0.120 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand29 | scale_param | 0.121 | 0.121 | -0.0007 | 0.0003 | no | guard metric 'fails' got worse (20.250 -> 20.375) |

## random_gate (results/compare_toy/random_gate_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.164 | 0.164 | -0.0001 | 0.0000 | no | got worse |
| rand1 | scale_param | 0.164 | 0.219 | -0.0552 | 0.0015 | no | guard metric 'fails' got worse (29.500 -> 30.750) |
| rand2 | scale_param | 0.164 | 0.164 | -0.0006 | 0.0000 | no | got worse |
| rand3 | scale_param | 0.164 | 0.164 | -0.0006 | 0.0001 | no | got worse |
| rand4 | scale_param | 0.164 | 0.164 | -0.0003 | 0.0000 | no | got worse |
| rand5 | scale_param | 0.164 | 0.164 | -0.0000 | 0.0000 | no | got worse |
| rand6 | scale_param | 0.164 | 0.152 | +0.0116 | 0.0011 | yes |  |
| rand7 | scale_param | 0.152 | 0.170 | -0.0183 | 0.0025 | no | guard metric 'fails' got worse (25.750 -> 26.875) |
| rand8 | scale_param | 0.152 | 0.155 | -0.0033 | 0.0004 | no | guard metric 'fails' got worse (25.750 -> 27.500) |
| rand9 | scale_param | 0.152 | 0.152 | -0.0002 | 0.0001 | no | got worse |
| rand10 | scale_param | 0.152 | 0.160 | -0.0075 | 0.0007 | no | guard metric 'fails' got worse (25.750 -> 27.875) |
| rand11 | scale_param | 0.152 | 0.163 | -0.0114 | 0.0009 | no | guard metric 'fails' got worse (25.750 -> 27.375) |
| rand12 | scale_param | 0.152 | 0.152 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand13 | scale_param | 0.152 | 0.136 | +0.0162 | 0.0013 | yes |  |
| rand14 | scale_param | 0.136 | 0.166 | -0.0296 | 0.0011 | no | guard metric 'fails' got worse (22.875 -> 28.750) |
| rand15 | scale_param | 0.136 | 0.133 | +0.0033 | 0.0002 | yes |  |
| rand16 | scale_param | 0.133 | 0.131 | +0.0022 | 0.0002 | yes |  |
| rand17 | scale_param | 0.131 | 0.129 | +0.0010 | 0.0000 | no | gain not larger than noise |
| rand18 | scale_param | 0.131 | 0.130 | +0.0002 | 0.0001 | no | gain not larger than noise |
| rand19 | scale_param | 0.131 | 0.131 | -0.0010 | 0.0001 | no | guard metric 'fails' got worse (22.000 -> 22.125) |
| rand20 | scale_param | 0.131 | 0.132 | -0.0010 | 0.0001 | no | guard metric 'fails' got worse (22.000 -> 22.250) |
| rand21 | scale_param | 0.131 | 0.130 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand22 | scale_param | 0.131 | 0.131 | -0.0002 | 0.0000 | no | got worse |
| rand23 | scale_param | 0.131 | 0.121 | +0.0090 | 0.0028 | yes |  |
| rand24 | scale_param | 0.121 | 0.122 | -0.0009 | 0.0001 | no | guard metric 'fails' got worse (19.375 -> 19.625) |
| rand25 | scale_param | 0.121 | 0.118 | +0.0039 | 0.0013 | yes |  |
| rand26 | scale_param | 0.118 | 0.118 | -0.0003 | 0.0001 | no | got worse |
| rand27 | scale_param | 0.118 | 0.120 | -0.0028 | 0.0004 | no | guard metric 'fails' got worse (18.250 -> 18.500) |
| rand28 | scale_param | 0.118 | 0.121 | -0.0031 | 0.0005 | no | guard metric 'fails' got worse (18.250 -> 18.875) |
| rand29 | scale_param | 0.118 | 0.117 | +0.0001 | 0.0001 | no | gain not larger than noise |

## random_gate (results/compare_toy/random_gate_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.161 | 0.164 | -0.0028 | 0.0001 | no | guard metric 'fails' got worse (28.250 -> 29.500) |
| rand1 | scale_param | 0.161 | 0.161 | -0.0000 | 0.0000 | no | got worse |
| rand2 | scale_param | 0.161 | 0.196 | -0.0351 | 0.0013 | no | guard metric 'fails' got worse (28.250 -> 30.875) |
| rand3 | scale_param | 0.161 | 0.159 | +0.0018 | 0.0002 | no | gain not larger than noise |
| rand4 | scale_param | 0.161 | 0.148 | +0.0129 | 0.0005 | yes |  |
| rand5 | scale_param | 0.148 | 0.149 | -0.0002 | 0.0002 | no | got worse |
| rand6 | scale_param | 0.148 | 0.160 | -0.0115 | 0.0012 | no | guard metric 'fails' got worse (25.500 -> 26.500) |
| rand7 | scale_param | 0.148 | 0.159 | -0.0104 | 0.0003 | no | guard metric 'fails' got worse (25.500 -> 27.750) |
| rand8 | scale_param | 0.148 | 0.148 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand9 | scale_param | 0.148 | 0.148 | +0.0004 | 0.0000 | no | gain not larger than noise |
| rand10 | scale_param | 0.148 | 0.176 | -0.0278 | 0.0016 | no | guard metric 'fails' got worse (25.500 -> 26.375) |
| rand11 | scale_param | 0.148 | 0.148 | -0.0002 | 0.0000 | no | got worse |
| rand12 | scale_param | 0.148 | 0.148 | -0.0000 | 0.0000 | no | got worse |
| rand13 | scale_param | 0.148 | 0.149 | -0.0005 | 0.0000 | no | guard metric 'fails' got worse (25.500 -> 25.625) |
| rand14 | scale_param | 0.148 | 0.208 | -0.0602 | 0.0029 | no | guard metric 'fails' got worse (25.500 -> 28.250) |
| rand15 | scale_param | 0.148 | 0.146 | +0.0028 | 0.0004 | yes |  |
| rand16 | scale_param | 0.146 | 0.146 | -0.0001 | 0.0000 | no | got worse |
| rand17 | scale_param | 0.146 | 0.211 | -0.0651 | 0.0014 | no | guard metric 'fails' got worse (24.875 -> 28.000) |
| rand18 | scale_param | 0.146 | 0.146 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand19 | scale_param | 0.146 | 0.146 | -0.0009 | 0.0001 | no | guard metric 'fails' got worse (24.875 -> 25.375) |
| rand20 | scale_param | 0.146 | 0.146 | -0.0002 | 0.0000 | no | got worse |
| rand21 | scale_param | 0.146 | 0.137 | +0.0089 | 0.0004 | yes |  |
| rand22 | scale_param | 0.137 | 0.137 | -0.0000 | 0.0000 | no | got worse |
| rand23 | scale_param | 0.137 | 0.135 | +0.0012 | 0.0002 | no | guard metric 'fails' got worse (23.000 -> 23.625) |
| rand24 | scale_param | 0.137 | 0.157 | -0.0200 | 0.0007 | no | guard metric 'fails' got worse (23.000 -> 26.625) |
| rand25 | scale_param | 0.137 | 0.128 | +0.0084 | 0.0006 | yes |  |
| rand26 | scale_param | 0.128 | 0.128 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand27 | scale_param | 0.128 | 0.139 | -0.0108 | 0.0006 | no | guard metric 'fails' got worse (21.500 -> 23.250) |
| rand28 | scale_param | 0.128 | 0.127 | +0.0009 | 0.0001 | no | gain not larger than noise |
| rand29 | scale_param | 0.128 | 0.128 | +0.0000 | 0.0000 | no | gain not larger than noise |

## random_gate (results/compare_toy/random_gate_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.163 | 0.163 | -0.0000 | 0.0000 | no | got worse |
| rand1 | scale_param | 0.163 | 0.205 | -0.0420 | 0.0021 | no | guard metric 'fails' got worse (28.750 -> 30.625) |
| rand2 | scale_param | 0.163 | 0.163 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand3 | scale_param | 0.163 | 0.163 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand4 | scale_param | 0.163 | 0.160 | +0.0029 | 0.0003 | yes |  |
| rand5 | scale_param | 0.160 | 0.160 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand6 | scale_param | 0.160 | 0.143 | +0.0162 | 0.0013 | yes |  |
| rand7 | scale_param | 0.143 | 0.144 | -0.0002 | 0.0001 | no | got worse |
| rand8 | scale_param | 0.143 | 0.151 | -0.0077 | 0.0005 | no | guard metric 'fails' got worse (23.500 -> 25.625) |
| rand9 | scale_param | 0.143 | 0.144 | -0.0001 | 0.0000 | no | guard metric 'fails' got worse (23.500 -> 23.625) |
| rand10 | scale_param | 0.143 | 0.150 | -0.0065 | 0.0005 | no | guard metric 'fails' got worse (23.500 -> 25.000) |
| rand11 | scale_param | 0.143 | 0.143 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand12 | scale_param | 0.143 | 0.141 | +0.0026 | 0.0007 | yes |  |
| rand13 | scale_param | 0.141 | 0.143 | -0.0020 | 0.0001 | no | guard metric 'fails' got worse (22.875 -> 23.625) |
| rand14 | scale_param | 0.141 | 0.141 | +0.0003 | 0.0000 | no | guard metric 'fails' got worse (22.875 -> 23.000) |
| rand15 | scale_param | 0.141 | 0.142 | -0.0008 | 0.0001 | no | guard metric 'fails' got worse (22.875 -> 23.250) |
| rand16 | scale_param | 0.141 | 0.143 | -0.0017 | 0.0000 | no | got worse |
| rand17 | scale_param | 0.141 | 0.141 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand18 | scale_param | 0.141 | 0.141 | -0.0000 | 0.0002 | no | guard metric 'fails' got worse (22.875 -> 23.375) |
| rand19 | scale_param | 0.141 | 0.140 | +0.0005 | 0.0001 | no | guard metric 'fails' got worse (22.875 -> 23.000) |
| rand20 | scale_param | 0.141 | 0.154 | -0.0133 | 0.0004 | no | guard metric 'fails' got worse (22.875 -> 26.500) |
| rand21 | scale_param | 0.141 | 0.141 | +0.0001 | 0.0000 | no | guard metric 'fails' got worse (22.875 -> 23.000) |
| rand22 | scale_param | 0.141 | 0.142 | -0.0015 | 0.0002 | no | guard metric 'fails' got worse (22.875 -> 23.500) |
| rand23 | scale_param | 0.141 | 0.136 | +0.0053 | 0.0007 | no | guard metric 'fails' got worse (22.875 -> 23.125) |
| rand24 | scale_param | 0.141 | 0.141 | +0.0002 | 0.0000 | no | guard metric 'fails' got worse (22.875 -> 23.125) |
| rand25 | scale_param | 0.141 | 0.141 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand26 | scale_param | 0.141 | 0.141 | -0.0000 | 0.0000 | no | got worse |
| rand27 | scale_param | 0.141 | 0.141 | -0.0000 | 0.0000 | no | guard metric 'fails' got worse (22.875 -> 23.000) |
| rand28 | scale_param | 0.141 | 0.198 | -0.0568 | 0.0018 | no | guard metric 'fails' got worse (22.875 -> 25.625) |
| rand29 | scale_param | 0.141 | 0.140 | +0.0006 | 0.0001 | no | gain not larger than noise |

## random_gate (results/compare_toy/random_gate_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.162 | 0.149 | +0.0130 | 0.0010 | yes |  |
| rand1 | scale_param | 0.149 | 0.149 | -0.0000 | 0.0000 | no | got worse |
| rand2 | scale_param | 0.149 | 0.150 | -0.0011 | 0.0000 | no | guard metric 'fails' got worse (26.625 -> 26.750) |
| rand3 | scale_param | 0.149 | 0.136 | +0.0127 | 0.0020 | yes |  |
| rand4 | scale_param | 0.136 | 0.136 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand5 | scale_param | 0.136 | 0.128 | +0.0081 | 0.0002 | yes |  |
| rand6 | scale_param | 0.128 | 0.127 | +0.0014 | 0.0000 | no | gain not larger than noise |
| rand7 | scale_param | 0.128 | 0.128 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand8 | scale_param | 0.128 | 0.128 | +0.0005 | 0.0001 | no | gain not larger than noise |
| rand9 | scale_param | 0.128 | 0.130 | -0.0020 | 0.0004 | no | guard metric 'fails' got worse (20.750 -> 21.500) |
| rand10 | scale_param | 0.128 | 0.128 | -0.0001 | 0.0001 | no | guard metric 'fails' got worse (20.750 -> 20.875) |
| rand11 | scale_param | 0.128 | 0.176 | -0.0479 | 0.0079 | no | guard metric 'fails' got worse (20.750 -> 25.250) |
| rand12 | scale_param | 0.128 | 0.128 | -0.0000 | 0.0000 | no | got worse |
| rand13 | scale_param | 0.128 | 0.124 | +0.0037 | 0.0021 | yes |  |
| rand14 | scale_param | 0.124 | 0.124 | -0.0000 | 0.0000 | no | got worse |
| rand15 | scale_param | 0.124 | 0.120 | +0.0044 | 0.0005 | yes |  |
| rand16 | scale_param | 0.120 | 0.124 | -0.0036 | 0.0021 | no | guard metric 'fails' got worse (19.125 -> 20.500) |
| rand17 | scale_param | 0.120 | 0.139 | -0.0188 | 0.0022 | no | guard metric 'fails' got worse (19.125 -> 20.250) |
| rand18 | scale_param | 0.120 | 0.114 | +0.0055 | 0.0008 | yes |  |
| rand19 | scale_param | 0.114 | 0.115 | -0.0008 | 0.0001 | no | guard metric 'fails' got worse (17.625 -> 18.000) |
| rand20 | scale_param | 0.114 | 0.114 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand21 | scale_param | 0.114 | 0.116 | -0.0014 | 0.0003 | no | guard metric 'fails' got worse (17.625 -> 17.875) |
| rand22 | scale_param | 0.114 | 0.115 | -0.0003 | 0.0003 | no | got worse |
| rand23 | scale_param | 0.114 | 0.114 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand24 | scale_param | 0.114 | 0.115 | -0.0005 | 0.0004 | no | guard metric 'fails' got worse (17.625 -> 17.875) |
| rand25 | scale_param | 0.114 | 0.115 | -0.0004 | 0.0001 | no | got worse |
| rand26 | scale_param | 0.114 | 0.116 | -0.0011 | 0.0004 | no | guard metric 'fails' got worse (17.625 -> 17.875) |
| rand27 | scale_param | 0.114 | 0.115 | -0.0008 | 0.0001 | no | got worse |
| rand28 | scale_param | 0.114 | 0.114 | +0.0001 | 0.0000 | no | guard metric 'fails' got worse (17.625 -> 17.750) |
| rand29 | scale_param | 0.114 | 0.115 | -0.0000 | 0.0001 | no | got worse |

## random_gate (results/compare_toy/random_gate_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.162 | 0.199 | -0.0370 | 0.0006 | no | guard metric 'fails' got worse (27.875 -> 34.375) |
| rand1 | scale_param | 0.162 | 0.157 | +0.0047 | 0.0001 | yes |  |
| rand2 | scale_param | 0.157 | 0.157 | +0.0001 | 0.0001 | no | guard metric 'fails' got worse (27.750 -> 28.125) |
| rand3 | scale_param | 0.157 | 0.157 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand4 | scale_param | 0.157 | 0.157 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand5 | scale_param | 0.157 | 0.250 | -0.0926 | 0.0024 | no | guard metric 'fails' got worse (27.750 -> 31.500) |
| rand6 | scale_param | 0.157 | 0.157 | +0.0004 | 0.0000 | no | gain not larger than noise |
| rand7 | scale_param | 0.157 | 0.162 | -0.0043 | 0.0005 | no | guard metric 'fails' got worse (27.750 -> 28.000) |
| rand8 | scale_param | 0.157 | 0.158 | -0.0003 | 0.0000 | no | got worse |
| rand9 | scale_param | 0.157 | 0.157 | +0.0006 | 0.0000 | no | gain not larger than noise |
| rand10 | scale_param | 0.157 | 0.158 | -0.0005 | 0.0002 | no | got worse |
| rand11 | scale_param | 0.157 | 0.146 | +0.0114 | 0.0003 | yes |  |
| rand12 | scale_param | 0.146 | 0.256 | -0.1104 | 0.0031 | no | guard metric 'fails' got worse (24.375 -> 31.125) |
| rand13 | scale_param | 0.146 | 0.146 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand14 | scale_param | 0.146 | 0.146 | +0.0003 | 0.0000 | no | gain not larger than noise |
| rand15 | scale_param | 0.146 | 0.145 | +0.0008 | 0.0002 | no | gain not larger than noise |
| rand16 | scale_param | 0.146 | 0.146 | -0.0001 | 0.0000 | no | guard metric 'fails' got worse (24.375 -> 24.750) |
| rand17 | scale_param | 0.146 | 0.181 | -0.0354 | 0.0014 | no | guard metric 'fails' got worse (24.375 -> 27.000) |
| rand18 | scale_param | 0.146 | 0.140 | +0.0060 | 0.0004 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.142 -> 0.146) |
| rand19 | scale_param | 0.146 | 0.148 | -0.0019 | 0.0009 | no | guard metric 'fails' got worse (24.375 -> 24.875) |
| rand20 | scale_param | 0.146 | 0.146 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand21 | scale_param | 0.146 | 0.146 | -0.0001 | 0.0000 | no | got worse |
| rand22 | scale_param | 0.146 | 0.146 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand23 | scale_param | 0.146 | 0.146 | -0.0001 | 0.0000 | no | guard metric 'fails' got worse (24.375 -> 24.500) |
| rand24 | scale_param | 0.146 | 0.147 | -0.0011 | 0.0002 | no | guard metric 'fails' got worse (24.375 -> 25.125) |
| rand25 | scale_param | 0.146 | 0.146 | -0.0000 | 0.0000 | no | got worse |
| rand26 | scale_param | 0.146 | 0.146 | +0.0002 | 0.0001 | no | gain not larger than noise |
| rand27 | scale_param | 0.146 | 0.142 | +0.0040 | 0.0003 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.142 -> 0.145) |
| rand28 | scale_param | 0.146 | 0.146 | -0.0002 | 0.0000 | no | got worse |
| rand29 | scale_param | 0.146 | 0.148 | -0.0022 | 0.0002 | no | guard metric 'fails' got worse (24.375 -> 25.250) |

## random_gate (results/compare_toy/random_gate_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.161 | 0.161 | -0.0002 | 0.0000 | no | guard metric 'fails' got worse (27.000 -> 27.125) |
| rand1 | scale_param | 0.161 | 0.163 | -0.0018 | 0.0003 | no | guard metric 'fails' got worse (27.000 -> 27.625) |
| rand2 | scale_param | 0.161 | 0.161 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand3 | scale_param | 0.161 | 0.148 | +0.0132 | 0.0009 | yes |  |
| rand4 | scale_param | 0.148 | 0.149 | -0.0013 | 0.0000 | no | guard metric 'fails' got worse (25.500 -> 25.625) |
| rand5 | scale_param | 0.148 | 0.125 | +0.0225 | 0.0012 | yes |  |
| rand6 | scale_param | 0.125 | 0.134 | -0.0087 | 0.0007 | no | guard metric 'fails' got worse (21.125 -> 22.375) |
| rand7 | scale_param | 0.125 | 0.126 | -0.0010 | 0.0007 | no | guard metric 'fails' got worse (21.125 -> 21.250) |
| rand8 | scale_param | 0.125 | 0.121 | +0.0041 | 0.0022 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.137 -> 0.142) |
| rand9 | scale_param | 0.125 | 0.121 | +0.0047 | 0.0023 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.137 -> 0.142) |
| rand10 | scale_param | 0.125 | 0.120 | +0.0053 | 0.0024 | no | held-out gate toy_arm/target/gate/seeds+3000000 got worse (0.137 -> 0.143) |
| rand11 | scale_param | 0.125 | 0.120 | +0.0057 | 0.0010 | yes |  |
| rand12 | scale_param | 0.120 | 0.117 | +0.0028 | 0.0003 | yes |  |
| rand13 | scale_param | 0.117 | 0.117 | +0.0002 | 0.0001 | no | guard metric 'fails' got worse (18.500 -> 18.625) |
| rand14 | scale_param | 0.117 | 0.119 | -0.0024 | 0.0003 | no | guard metric 'fails' got worse (18.500 -> 18.875) |
| rand15 | scale_param | 0.117 | 0.120 | -0.0037 | 0.0002 | no | guard metric 'fails' got worse (18.500 -> 19.250) |
| rand16 | scale_param | 0.117 | 0.117 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand17 | scale_param | 0.117 | 0.280 | -0.1631 | 0.0035 | no | guard metric 'fails' got worse (18.500 -> 30.125) |
| rand18 | scale_param | 0.117 | 0.118 | -0.0011 | 0.0002 | no | guard metric 'fails' got worse (18.500 -> 19.125) |
| rand19 | scale_param | 0.117 | 0.117 | -0.0006 | 0.0001 | no | guard metric 'fails' got worse (18.500 -> 18.625) |
| rand20 | scale_param | 0.117 | 0.117 | +0.0003 | 0.0001 | no | gain not larger than noise |
| rand21 | scale_param | 0.117 | 0.118 | -0.0016 | 0.0003 | no | guard metric 'fails' got worse (18.500 -> 19.125) |
| rand22 | scale_param | 0.117 | 0.116 | +0.0011 | 0.0002 | no | gain not larger than noise |
| rand23 | scale_param | 0.117 | 0.111 | +0.0058 | 0.0007 | yes |  |
| rand24 | scale_param | 0.111 | 0.111 | +0.0004 | 0.0001 | no | gain not larger than noise |
| rand25 | scale_param | 0.111 | 0.214 | -0.1032 | 0.0039 | no | guard metric 'fails' got worse (17.125 -> 23.625) |
| rand26 | scale_param | 0.111 | 0.117 | -0.0057 | 0.0003 | no | guard metric 'fails' got worse (17.125 -> 18.500) |
| rand27 | scale_param | 0.111 | 0.111 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand28 | scale_param | 0.111 | 0.115 | -0.0043 | 0.0009 | no | guard metric 'fails' got worse (17.125 -> 17.500) |
| rand29 | scale_param | 0.111 | 0.111 | -0.0000 | 0.0001 | no | got worse |

## random (results/compare_toy/random_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.163 | 0.188 | -0.0253 | 0.0029 | no | guard metric 'fails' got worse (29.125 -> 29.750) |
| rand1 | scale_param | 0.163 | 0.171 | -0.0081 | 0.0005 | no | got worse |
| rand2 | scale_param | 0.163 | 0.165 | -0.0024 | 0.0008 | no | guard metric 'fails' got worse (29.125 -> 29.750) |
| rand3 | scale_param | 0.163 | 0.164 | -0.0017 | 0.0001 | no | got worse |
| rand4 | scale_param | 0.163 | 0.163 | -0.0000 | 0.0000 | no | got worse |
| rand5 | scale_param | 0.163 | 0.170 | -0.0071 | 0.0013 | no | got worse |
| rand6 | scale_param | 0.163 | 0.163 | -0.0000 | 0.0000 | no | got worse |
| rand7 | scale_param | 0.163 | 0.161 | +0.0022 | 0.0002 | yes |  |
| rand8 | scale_param | 0.161 | 0.160 | +0.0008 | 0.0000 | no | gain not larger than noise |
| rand9 | scale_param | 0.161 | 0.160 | +0.0003 | 0.0000 | no | gain not larger than noise |
| rand10 | scale_param | 0.161 | 0.158 | +0.0025 | 0.0002 | yes |  |
| rand11 | scale_param | 0.158 | 0.159 | -0.0014 | 0.0002 | no | guard metric 'fails' got worse (27.750 -> 28.125) |
| rand12 | scale_param | 0.158 | 0.158 | -0.0004 | 0.0000 | no | guard metric 'fails' got worse (27.750 -> 27.875) |
| rand13 | scale_param | 0.158 | 0.158 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand14 | scale_param | 0.158 | 0.158 | -0.0000 | 0.0000 | no | got worse |
| rand15 | scale_param | 0.158 | 0.169 | -0.0105 | 0.0033 | no | guard metric 'fails' got worse (27.750 -> 28.625) |
| rand16 | scale_param | 0.158 | 0.148 | +0.0098 | 0.0006 | yes |  |
| rand17 | scale_param | 0.148 | 0.172 | -0.0236 | 0.0007 | no | guard metric 'fails' got worse (25.000 -> 26.500) |
| rand18 | scale_param | 0.148 | 0.148 | -0.0000 | 0.0000 | no | got worse |
| rand19 | scale_param | 0.148 | 0.150 | -0.0013 | 0.0001 | no | guard metric 'fails' got worse (25.000 -> 25.500) |
| rand20 | scale_param | 0.148 | 0.148 | +0.0005 | 0.0001 | no | gain not larger than noise |
| rand21 | scale_param | 0.148 | 0.148 | +0.0004 | 0.0001 | no | gain not larger than noise |
| rand22 | scale_param | 0.148 | 0.166 | -0.0174 | 0.0005 | no | guard metric 'fails' got worse (25.000 -> 29.000) |
| rand23 | scale_param | 0.148 | 0.155 | -0.0069 | 0.0002 | no | guard metric 'fails' got worse (25.000 -> 26.500) |
| rand24 | scale_param | 0.148 | 0.148 | +0.0002 | 0.0001 | no | gain not larger than noise |
| rand25 | scale_param | 0.148 | 0.148 | -0.0001 | 0.0000 | no | got worse |
| rand26 | scale_param | 0.148 | 0.147 | +0.0010 | 0.0003 | no | guard metric 'fails' got worse (25.000 -> 25.125) |
| rand27 | scale_param | 0.148 | 0.135 | +0.0128 | 0.0008 | yes |  |
| rand28 | scale_param | 0.135 | 0.136 | -0.0001 | 0.0034 | no | got worse |
| rand29 | scale_param | 0.135 | 0.128 | +0.0075 | 0.0014 | yes |  |

## random (results/compare_toy/random_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.160 | 0.160 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand1 | scale_param | 0.160 | 0.162 | -0.0015 | 0.0002 | no | guard metric 'fails' got worse (28.375 -> 28.750) |
| rand2 | scale_param | 0.160 | 0.160 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand3 | scale_param | 0.160 | 0.161 | -0.0003 | 0.0003 | no | got worse |
| rand4 | scale_param | 0.160 | 0.158 | +0.0027 | 0.0001 | yes |  |
| rand5 | scale_param | 0.158 | 0.156 | +0.0019 | 0.0001 | no | gain not larger than noise |
| rand6 | scale_param | 0.158 | 0.178 | -0.0208 | 0.0006 | no | guard metric 'fails' got worse (27.625 -> 31.875) |
| rand7 | scale_param | 0.158 | 0.157 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand8 | scale_param | 0.158 | 0.186 | -0.0286 | 0.0018 | no | guard metric 'fails' got worse (27.625 -> 29.500) |
| rand9 | scale_param | 0.158 | 0.250 | -0.0925 | 0.0019 | no | guard metric 'fails' got worse (27.625 -> 32.625) |
| rand10 | scale_param | 0.158 | 0.161 | -0.0032 | 0.0002 | no | guard metric 'fails' got worse (27.625 -> 28.500) |
| rand11 | scale_param | 0.158 | 0.158 | -0.0000 | 0.0000 | no | got worse |
| rand12 | scale_param | 0.158 | 0.160 | -0.0019 | 0.0002 | no | guard metric 'fails' got worse (27.625 -> 28.375) |
| rand13 | scale_param | 0.158 | 0.156 | +0.0017 | 0.0004 | no | guard metric 'fails' got worse (27.625 -> 28.250) |
| rand14 | scale_param | 0.158 | 0.193 | -0.0352 | 0.0011 | no | guard metric 'fails' got worse (27.625 -> 33.750) |
| rand15 | scale_param | 0.158 | 0.158 | -0.0000 | 0.0000 | no | got worse |
| rand16 | scale_param | 0.158 | 0.159 | -0.0012 | 0.0001 | no | guard metric 'fails' got worse (27.625 -> 27.875) |
| rand17 | scale_param | 0.158 | 0.159 | -0.0019 | 0.0001 | no | guard metric 'fails' got worse (27.625 -> 28.125) |
| rand18 | scale_param | 0.158 | 0.158 | -0.0000 | 0.0000 | no | got worse |
| rand19 | scale_param | 0.158 | 0.343 | -0.1856 | 0.0039 | no | guard metric 'fails' got worse (27.625 -> 36.875) |
| rand20 | scale_param | 0.158 | 0.158 | -0.0002 | 0.0000 | no | got worse |
| rand21 | scale_param | 0.158 | 0.156 | +0.0016 | 0.0001 | no | gain not larger than noise |
| rand22 | scale_param | 0.158 | 0.158 | -0.0000 | 0.0000 | no | got worse |
| rand23 | scale_param | 0.158 | 0.160 | -0.0022 | 0.0002 | no | guard metric 'fails' got worse (27.625 -> 28.375) |
| rand24 | scale_param | 0.158 | 0.159 | -0.0011 | 0.0002 | no | guard metric 'fails' got worse (27.625 -> 28.000) |
| rand25 | scale_param | 0.158 | 0.156 | +0.0016 | 0.0002 | no | gain not larger than noise |
| rand26 | scale_param | 0.158 | 0.145 | +0.0123 | 0.0009 | yes |  |
| rand27 | scale_param | 0.145 | 0.145 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand28 | scale_param | 0.145 | 0.149 | -0.0037 | 0.0004 | no | guard metric 'fails' got worse (24.125 -> 25.250) |
| rand29 | scale_param | 0.145 | 0.147 | -0.0016 | 0.0002 | no | guard metric 'fails' got worse (24.125 -> 24.375) |

## random (results/compare_toy/random_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.164 | 0.242 | -0.0784 | 0.0015 | no | guard metric 'fails' got worse (28.875 -> 33.375) |
| rand1 | scale_param | 0.164 | 0.163 | +0.0014 | 0.0001 | no | gain not larger than noise |
| rand2 | scale_param | 0.164 | 0.163 | +0.0010 | 0.0000 | no | gain not larger than noise |
| rand3 | scale_param | 0.164 | 0.353 | -0.1890 | 0.0028 | no | guard metric 'fails' got worse (28.875 -> 37.875) |
| rand4 | scale_param | 0.164 | 0.164 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand5 | scale_param | 0.164 | 0.163 | +0.0014 | 0.0001 | no | gain not larger than noise |
| rand6 | scale_param | 0.164 | 0.176 | -0.0120 | 0.0002 | no | guard metric 'fails' got worse (28.875 -> 31.625) |
| rand7 | scale_param | 0.164 | 0.157 | +0.0070 | 0.0002 | yes |  |
| rand8 | scale_param | 0.157 | 0.149 | +0.0080 | 0.0005 | yes |  |
| rand9 | scale_param | 0.149 | 0.149 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand10 | scale_param | 0.149 | 0.149 | -0.0000 | 0.0000 | no | got worse |
| rand11 | scale_param | 0.149 | 0.151 | -0.0017 | 0.0002 | no | guard metric 'fails' got worse (25.750 -> 26.250) |
| rand12 | scale_param | 0.149 | 0.136 | +0.0132 | 0.0005 | yes |  |
| rand13 | scale_param | 0.136 | 0.137 | -0.0011 | 0.0001 | no | guard metric 'fails' got worse (22.250 -> 22.750) |
| rand14 | scale_param | 0.136 | 0.125 | +0.0106 | 0.0007 | yes |  |
| rand15 | scale_param | 0.125 | 0.127 | -0.0022 | 0.0030 | no | got worse |
| rand16 | scale_param | 0.125 | 0.125 | -0.0000 | 0.0000 | no | got worse |
| rand17 | scale_param | 0.125 | 0.124 | +0.0008 | 0.0001 | no | gain not larger than noise |
| rand18 | scale_param | 0.125 | 0.125 | -0.0000 | 0.0000 | no | got worse |
| rand19 | scale_param | 0.125 | 0.125 | -0.0000 | 0.0000 | no | got worse |
| rand20 | scale_param | 0.125 | 0.125 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand21 | scale_param | 0.125 | 0.125 | -0.0000 | 0.0000 | no | got worse |
| rand22 | scale_param | 0.125 | 0.126 | -0.0010 | 0.0001 | no | guard metric 'fails' got worse (20.375 -> 20.625) |
| rand23 | scale_param | 0.125 | 0.124 | +0.0009 | 0.0003 | no | gain not larger than noise |
| rand24 | scale_param | 0.125 | 0.129 | -0.0034 | 0.0013 | no | got worse |
| rand25 | scale_param | 0.125 | 0.125 | +0.0006 | 0.0001 | no | gain not larger than noise |
| rand26 | scale_param | 0.125 | 0.137 | -0.0120 | 0.0012 | no | guard metric 'fails' got worse (20.375 -> 22.625) |
| rand27 | scale_param | 0.125 | 0.125 | -0.0000 | 0.0000 | no | got worse |
| rand28 | scale_param | 0.125 | 0.126 | -0.0012 | 0.0003 | no | guard metric 'fails' got worse (20.375 -> 20.500) |
| rand29 | scale_param | 0.125 | 0.121 | +0.0037 | 0.0007 | yes |  |

## random (results/compare_toy/random_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.161 | 0.147 | +0.0141 | 0.0007 | yes |  |
| rand1 | scale_param | 0.147 | 0.147 | -0.0000 | 0.0000 | no | got worse |
| rand2 | scale_param | 0.147 | 0.147 | +0.0004 | 0.0000 | no | gain not larger than noise |
| rand3 | scale_param | 0.147 | 0.147 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand4 | scale_param | 0.147 | 0.145 | +0.0022 | 0.0004 | yes |  |
| rand5 | scale_param | 0.145 | 0.145 | -0.0000 | 0.0000 | no | got worse |
| rand6 | scale_param | 0.145 | 0.145 | -0.0001 | 0.0000 | no | got worse |
| rand7 | scale_param | 0.145 | 0.145 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand8 | scale_param | 0.145 | 0.150 | -0.0052 | 0.0003 | no | guard metric 'fails' got worse (24.625 -> 25.750) |
| rand9 | scale_param | 0.145 | 0.142 | +0.0035 | 0.0002 | yes |  |
| rand10 | scale_param | 0.142 | 0.133 | +0.0083 | 0.0029 | yes |  |
| rand11 | scale_param | 0.133 | 0.137 | -0.0040 | 0.0008 | no | guard metric 'fails' got worse (21.375 -> 22.500) |
| rand12 | scale_param | 0.133 | 0.131 | +0.0027 | 0.0002 | yes |  |
| rand13 | scale_param | 0.131 | 0.132 | -0.0013 | 0.0001 | no | guard metric 'fails' got worse (20.625 -> 20.750) |
| rand14 | scale_param | 0.131 | 0.132 | -0.0011 | 0.0002 | no | guard metric 'fails' got worse (20.625 -> 20.750) |
| rand15 | scale_param | 0.131 | 0.118 | +0.0126 | 0.0024 | yes |  |
| rand16 | scale_param | 0.118 | 0.119 | -0.0007 | 0.0001 | no | got worse |
| rand17 | scale_param | 0.118 | 0.119 | -0.0007 | 0.0017 | no | got worse |
| rand18 | scale_param | 0.118 | 0.118 | +0.0001 | 0.0002 | no | guard metric 'fails' got worse (19.625 -> 19.750) |
| rand19 | scale_param | 0.118 | 0.118 | -0.0001 | 0.0001 | no | guard metric 'fails' got worse (19.625 -> 19.875) |
| rand20 | scale_param | 0.118 | 0.118 | -0.0000 | 0.0000 | no | got worse |
| rand21 | scale_param | 0.118 | 0.118 | +0.0004 | 0.0002 | no | guard metric 'fails' got worse (19.625 -> 19.875) |
| rand22 | scale_param | 0.118 | 0.120 | -0.0023 | 0.0033 | no | got worse |
| rand23 | scale_param | 0.118 | 0.124 | -0.0064 | 0.0014 | no | guard metric 'fails' got worse (19.625 -> 21.000) |
| rand24 | scale_param | 0.118 | 0.118 | -0.0001 | 0.0001 | no | got worse |
| rand25 | scale_param | 0.118 | 0.126 | -0.0084 | 0.0031 | no | guard metric 'fails' got worse (19.625 -> 20.500) |
| rand26 | scale_param | 0.118 | 0.120 | -0.0021 | 0.0006 | no | guard metric 'fails' got worse (19.625 -> 20.375) |
| rand27 | scale_param | 0.118 | 0.120 | -0.0020 | 0.0005 | no | guard metric 'fails' got worse (19.625 -> 19.875) |
| rand28 | scale_param | 0.118 | 0.118 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand29 | scale_param | 0.118 | 0.118 | -0.0004 | 0.0002 | no | guard metric 'fails' got worse (19.625 -> 19.750) |

## random (results/compare_toy/random_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.164 | 0.164 | -0.0001 | 0.0000 | no | got worse |
| rand1 | scale_param | 0.164 | 0.219 | -0.0552 | 0.0015 | no | guard metric 'fails' got worse (29.500 -> 30.750) |
| rand2 | scale_param | 0.164 | 0.164 | -0.0006 | 0.0000 | no | got worse |
| rand3 | scale_param | 0.164 | 0.164 | -0.0006 | 0.0001 | no | got worse |
| rand4 | scale_param | 0.164 | 0.164 | -0.0003 | 0.0000 | no | got worse |
| rand5 | scale_param | 0.164 | 0.164 | -0.0000 | 0.0000 | no | got worse |
| rand6 | scale_param | 0.164 | 0.152 | +0.0116 | 0.0011 | yes |  |
| rand7 | scale_param | 0.152 | 0.170 | -0.0183 | 0.0025 | no | guard metric 'fails' got worse (25.750 -> 26.875) |
| rand8 | scale_param | 0.152 | 0.155 | -0.0033 | 0.0004 | no | guard metric 'fails' got worse (25.750 -> 27.500) |
| rand9 | scale_param | 0.152 | 0.152 | -0.0002 | 0.0001 | no | got worse |
| rand10 | scale_param | 0.152 | 0.160 | -0.0075 | 0.0007 | no | guard metric 'fails' got worse (25.750 -> 27.875) |
| rand11 | scale_param | 0.152 | 0.163 | -0.0114 | 0.0009 | no | guard metric 'fails' got worse (25.750 -> 27.375) |
| rand12 | scale_param | 0.152 | 0.152 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand13 | scale_param | 0.152 | 0.136 | +0.0162 | 0.0013 | yes |  |
| rand14 | scale_param | 0.136 | 0.166 | -0.0296 | 0.0011 | no | guard metric 'fails' got worse (22.875 -> 28.750) |
| rand15 | scale_param | 0.136 | 0.133 | +0.0033 | 0.0002 | yes |  |
| rand16 | scale_param | 0.133 | 0.131 | +0.0022 | 0.0002 | yes |  |
| rand17 | scale_param | 0.131 | 0.129 | +0.0010 | 0.0000 | no | gain not larger than noise |
| rand18 | scale_param | 0.131 | 0.130 | +0.0002 | 0.0001 | no | gain not larger than noise |
| rand19 | scale_param | 0.131 | 0.131 | -0.0010 | 0.0001 | no | guard metric 'fails' got worse (22.000 -> 22.125) |
| rand20 | scale_param | 0.131 | 0.132 | -0.0010 | 0.0001 | no | guard metric 'fails' got worse (22.000 -> 22.250) |
| rand21 | scale_param | 0.131 | 0.130 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand22 | scale_param | 0.131 | 0.131 | -0.0002 | 0.0000 | no | got worse |
| rand23 | scale_param | 0.131 | 0.121 | +0.0090 | 0.0028 | yes |  |
| rand24 | scale_param | 0.121 | 0.122 | -0.0009 | 0.0001 | no | guard metric 'fails' got worse (19.375 -> 19.625) |
| rand25 | scale_param | 0.121 | 0.118 | +0.0039 | 0.0013 | yes |  |
| rand26 | scale_param | 0.118 | 0.118 | -0.0003 | 0.0001 | no | got worse |
| rand27 | scale_param | 0.118 | 0.120 | -0.0028 | 0.0004 | no | guard metric 'fails' got worse (18.250 -> 18.500) |
| rand28 | scale_param | 0.118 | 0.121 | -0.0031 | 0.0005 | no | guard metric 'fails' got worse (18.250 -> 18.875) |
| rand29 | scale_param | 0.118 | 0.117 | +0.0001 | 0.0001 | no | gain not larger than noise |

## random (results/compare_toy/random_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.161 | 0.164 | -0.0028 | 0.0001 | no | guard metric 'fails' got worse (28.250 -> 29.500) |
| rand1 | scale_param | 0.161 | 0.161 | -0.0000 | 0.0000 | no | got worse |
| rand2 | scale_param | 0.161 | 0.196 | -0.0351 | 0.0013 | no | guard metric 'fails' got worse (28.250 -> 30.875) |
| rand3 | scale_param | 0.161 | 0.159 | +0.0018 | 0.0002 | no | gain not larger than noise |
| rand4 | scale_param | 0.161 | 0.148 | +0.0129 | 0.0005 | yes |  |
| rand5 | scale_param | 0.148 | 0.149 | -0.0002 | 0.0002 | no | got worse |
| rand6 | scale_param | 0.148 | 0.160 | -0.0115 | 0.0012 | no | guard metric 'fails' got worse (25.500 -> 26.500) |
| rand7 | scale_param | 0.148 | 0.159 | -0.0104 | 0.0003 | no | guard metric 'fails' got worse (25.500 -> 27.750) |
| rand8 | scale_param | 0.148 | 0.148 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand9 | scale_param | 0.148 | 0.148 | +0.0004 | 0.0000 | no | gain not larger than noise |
| rand10 | scale_param | 0.148 | 0.176 | -0.0278 | 0.0016 | no | guard metric 'fails' got worse (25.500 -> 26.375) |
| rand11 | scale_param | 0.148 | 0.148 | -0.0002 | 0.0000 | no | got worse |
| rand12 | scale_param | 0.148 | 0.148 | -0.0000 | 0.0000 | no | got worse |
| rand13 | scale_param | 0.148 | 0.149 | -0.0005 | 0.0000 | no | guard metric 'fails' got worse (25.500 -> 25.625) |
| rand14 | scale_param | 0.148 | 0.208 | -0.0602 | 0.0029 | no | guard metric 'fails' got worse (25.500 -> 28.250) |
| rand15 | scale_param | 0.148 | 0.146 | +0.0028 | 0.0004 | yes |  |
| rand16 | scale_param | 0.146 | 0.146 | -0.0001 | 0.0000 | no | got worse |
| rand17 | scale_param | 0.146 | 0.211 | -0.0651 | 0.0014 | no | guard metric 'fails' got worse (24.875 -> 28.000) |
| rand18 | scale_param | 0.146 | 0.146 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand19 | scale_param | 0.146 | 0.146 | -0.0009 | 0.0001 | no | guard metric 'fails' got worse (24.875 -> 25.375) |
| rand20 | scale_param | 0.146 | 0.146 | -0.0002 | 0.0000 | no | got worse |
| rand21 | scale_param | 0.146 | 0.137 | +0.0089 | 0.0004 | yes |  |
| rand22 | scale_param | 0.137 | 0.137 | -0.0000 | 0.0000 | no | got worse |
| rand23 | scale_param | 0.137 | 0.135 | +0.0012 | 0.0002 | no | guard metric 'fails' got worse (23.000 -> 23.625) |
| rand24 | scale_param | 0.137 | 0.157 | -0.0200 | 0.0007 | no | guard metric 'fails' got worse (23.000 -> 26.625) |
| rand25 | scale_param | 0.137 | 0.128 | +0.0084 | 0.0006 | yes |  |
| rand26 | scale_param | 0.128 | 0.128 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand27 | scale_param | 0.128 | 0.139 | -0.0108 | 0.0006 | no | guard metric 'fails' got worse (21.500 -> 23.250) |
| rand28 | scale_param | 0.128 | 0.127 | +0.0009 | 0.0001 | no | gain not larger than noise |
| rand29 | scale_param | 0.128 | 0.128 | +0.0000 | 0.0000 | no | gain not larger than noise |

## random (results/compare_toy/random_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.163 | 0.163 | -0.0000 | 0.0000 | no | got worse |
| rand1 | scale_param | 0.163 | 0.205 | -0.0420 | 0.0021 | no | guard metric 'fails' got worse (28.750 -> 30.625) |
| rand2 | scale_param | 0.163 | 0.163 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand3 | scale_param | 0.163 | 0.163 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand4 | scale_param | 0.163 | 0.160 | +0.0029 | 0.0003 | yes |  |
| rand5 | scale_param | 0.160 | 0.160 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand6 | scale_param | 0.160 | 0.143 | +0.0162 | 0.0013 | yes |  |
| rand7 | scale_param | 0.143 | 0.144 | -0.0002 | 0.0001 | no | got worse |
| rand8 | scale_param | 0.143 | 0.151 | -0.0077 | 0.0005 | no | guard metric 'fails' got worse (23.500 -> 25.625) |
| rand9 | scale_param | 0.143 | 0.144 | -0.0001 | 0.0000 | no | guard metric 'fails' got worse (23.500 -> 23.625) |
| rand10 | scale_param | 0.143 | 0.150 | -0.0065 | 0.0005 | no | guard metric 'fails' got worse (23.500 -> 25.000) |
| rand11 | scale_param | 0.143 | 0.143 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand12 | scale_param | 0.143 | 0.141 | +0.0026 | 0.0007 | yes |  |
| rand13 | scale_param | 0.141 | 0.143 | -0.0020 | 0.0001 | no | guard metric 'fails' got worse (22.875 -> 23.625) |
| rand14 | scale_param | 0.141 | 0.141 | +0.0003 | 0.0000 | no | guard metric 'fails' got worse (22.875 -> 23.000) |
| rand15 | scale_param | 0.141 | 0.142 | -0.0008 | 0.0001 | no | guard metric 'fails' got worse (22.875 -> 23.250) |
| rand16 | scale_param | 0.141 | 0.143 | -0.0017 | 0.0000 | no | got worse |
| rand17 | scale_param | 0.141 | 0.141 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand18 | scale_param | 0.141 | 0.141 | -0.0000 | 0.0002 | no | guard metric 'fails' got worse (22.875 -> 23.375) |
| rand19 | scale_param | 0.141 | 0.140 | +0.0005 | 0.0001 | no | guard metric 'fails' got worse (22.875 -> 23.000) |
| rand20 | scale_param | 0.141 | 0.154 | -0.0133 | 0.0004 | no | guard metric 'fails' got worse (22.875 -> 26.500) |
| rand21 | scale_param | 0.141 | 0.141 | +0.0001 | 0.0000 | no | guard metric 'fails' got worse (22.875 -> 23.000) |
| rand22 | scale_param | 0.141 | 0.142 | -0.0015 | 0.0002 | no | guard metric 'fails' got worse (22.875 -> 23.500) |
| rand23 | scale_param | 0.141 | 0.136 | +0.0053 | 0.0007 | no | guard metric 'fails' got worse (22.875 -> 23.125) |
| rand24 | scale_param | 0.141 | 0.141 | +0.0002 | 0.0000 | no | guard metric 'fails' got worse (22.875 -> 23.125) |
| rand25 | scale_param | 0.141 | 0.141 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand26 | scale_param | 0.141 | 0.141 | -0.0000 | 0.0000 | no | got worse |
| rand27 | scale_param | 0.141 | 0.141 | -0.0000 | 0.0000 | no | guard metric 'fails' got worse (22.875 -> 23.000) |
| rand28 | scale_param | 0.141 | 0.198 | -0.0568 | 0.0018 | no | guard metric 'fails' got worse (22.875 -> 25.625) |
| rand29 | scale_param | 0.141 | 0.140 | +0.0006 | 0.0001 | no | gain not larger than noise |

## random (results/compare_toy/random_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.162 | 0.149 | +0.0130 | 0.0010 | yes |  |
| rand1 | scale_param | 0.149 | 0.149 | -0.0000 | 0.0000 | no | got worse |
| rand2 | scale_param | 0.149 | 0.150 | -0.0011 | 0.0000 | no | guard metric 'fails' got worse (26.625 -> 26.750) |
| rand3 | scale_param | 0.149 | 0.136 | +0.0127 | 0.0020 | yes |  |
| rand4 | scale_param | 0.136 | 0.136 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand5 | scale_param | 0.136 | 0.128 | +0.0081 | 0.0002 | yes |  |
| rand6 | scale_param | 0.128 | 0.127 | +0.0014 | 0.0000 | no | gain not larger than noise |
| rand7 | scale_param | 0.128 | 0.128 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand8 | scale_param | 0.128 | 0.128 | +0.0005 | 0.0001 | no | gain not larger than noise |
| rand9 | scale_param | 0.128 | 0.130 | -0.0020 | 0.0004 | no | guard metric 'fails' got worse (20.750 -> 21.500) |
| rand10 | scale_param | 0.128 | 0.128 | -0.0001 | 0.0001 | no | guard metric 'fails' got worse (20.750 -> 20.875) |
| rand11 | scale_param | 0.128 | 0.176 | -0.0479 | 0.0079 | no | guard metric 'fails' got worse (20.750 -> 25.250) |
| rand12 | scale_param | 0.128 | 0.128 | -0.0000 | 0.0000 | no | got worse |
| rand13 | scale_param | 0.128 | 0.124 | +0.0037 | 0.0021 | yes |  |
| rand14 | scale_param | 0.124 | 0.124 | -0.0000 | 0.0000 | no | got worse |
| rand15 | scale_param | 0.124 | 0.120 | +0.0044 | 0.0005 | yes |  |
| rand16 | scale_param | 0.120 | 0.124 | -0.0036 | 0.0021 | no | guard metric 'fails' got worse (19.125 -> 20.500) |
| rand17 | scale_param | 0.120 | 0.139 | -0.0188 | 0.0022 | no | guard metric 'fails' got worse (19.125 -> 20.250) |
| rand18 | scale_param | 0.120 | 0.114 | +0.0055 | 0.0008 | yes |  |
| rand19 | scale_param | 0.114 | 0.115 | -0.0008 | 0.0001 | no | guard metric 'fails' got worse (17.625 -> 18.000) |
| rand20 | scale_param | 0.114 | 0.114 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand21 | scale_param | 0.114 | 0.116 | -0.0014 | 0.0003 | no | guard metric 'fails' got worse (17.625 -> 17.875) |
| rand22 | scale_param | 0.114 | 0.115 | -0.0003 | 0.0003 | no | got worse |
| rand23 | scale_param | 0.114 | 0.114 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand24 | scale_param | 0.114 | 0.115 | -0.0005 | 0.0004 | no | guard metric 'fails' got worse (17.625 -> 17.875) |
| rand25 | scale_param | 0.114 | 0.115 | -0.0004 | 0.0001 | no | got worse |
| rand26 | scale_param | 0.114 | 0.116 | -0.0011 | 0.0004 | no | guard metric 'fails' got worse (17.625 -> 17.875) |
| rand27 | scale_param | 0.114 | 0.115 | -0.0008 | 0.0001 | no | got worse |
| rand28 | scale_param | 0.114 | 0.114 | +0.0001 | 0.0000 | no | guard metric 'fails' got worse (17.625 -> 17.750) |
| rand29 | scale_param | 0.114 | 0.115 | -0.0000 | 0.0001 | no | got worse |

## random (results/compare_toy/random_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.162 | 0.199 | -0.0370 | 0.0006 | no | guard metric 'fails' got worse (27.875 -> 34.375) |
| rand1 | scale_param | 0.162 | 0.157 | +0.0047 | 0.0001 | yes |  |
| rand2 | scale_param | 0.157 | 0.157 | +0.0001 | 0.0001 | no | guard metric 'fails' got worse (27.750 -> 28.125) |
| rand3 | scale_param | 0.157 | 0.157 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand4 | scale_param | 0.157 | 0.157 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand5 | scale_param | 0.157 | 0.250 | -0.0926 | 0.0024 | no | guard metric 'fails' got worse (27.750 -> 31.500) |
| rand6 | scale_param | 0.157 | 0.157 | +0.0004 | 0.0000 | no | gain not larger than noise |
| rand7 | scale_param | 0.157 | 0.162 | -0.0043 | 0.0005 | no | guard metric 'fails' got worse (27.750 -> 28.000) |
| rand8 | scale_param | 0.157 | 0.158 | -0.0003 | 0.0000 | no | got worse |
| rand9 | scale_param | 0.157 | 0.157 | +0.0006 | 0.0000 | no | gain not larger than noise |
| rand10 | scale_param | 0.157 | 0.158 | -0.0005 | 0.0002 | no | got worse |
| rand11 | scale_param | 0.157 | 0.146 | +0.0114 | 0.0003 | yes |  |
| rand12 | scale_param | 0.146 | 0.256 | -0.1104 | 0.0031 | no | guard metric 'fails' got worse (24.375 -> 31.125) |
| rand13 | scale_param | 0.146 | 0.146 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand14 | scale_param | 0.146 | 0.146 | +0.0003 | 0.0000 | no | gain not larger than noise |
| rand15 | scale_param | 0.146 | 0.145 | +0.0008 | 0.0002 | no | gain not larger than noise |
| rand16 | scale_param | 0.146 | 0.146 | -0.0001 | 0.0000 | no | guard metric 'fails' got worse (24.375 -> 24.750) |
| rand17 | scale_param | 0.146 | 0.181 | -0.0354 | 0.0014 | no | guard metric 'fails' got worse (24.375 -> 27.000) |
| rand18 | scale_param | 0.146 | 0.140 | +0.0060 | 0.0004 | yes |  |
| rand19 | scale_param | 0.140 | 0.143 | -0.0025 | 0.0010 | no | guard metric 'fails' got worse (23.000 -> 23.250) |
| rand20 | scale_param | 0.140 | 0.140 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand21 | scale_param | 0.140 | 0.140 | -0.0001 | 0.0000 | no | got worse |
| rand22 | scale_param | 0.140 | 0.140 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand23 | scale_param | 0.140 | 0.140 | -0.0001 | 0.0000 | no | got worse |
| rand24 | scale_param | 0.140 | 0.141 | -0.0012 | 0.0002 | no | guard metric 'fails' got worse (23.000 -> 23.625) |
| rand25 | scale_param | 0.140 | 0.140 | -0.0000 | 0.0000 | no | got worse |
| rand26 | scale_param | 0.140 | 0.140 | +0.0002 | 0.0001 | no | gain not larger than noise |
| rand27 | scale_param | 0.140 | 0.137 | +0.0028 | 0.0003 | yes |  |
| rand28 | scale_param | 0.137 | 0.137 | -0.0002 | 0.0000 | no | got worse |
| rand29 | scale_param | 0.137 | 0.138 | -0.0010 | 0.0003 | no | guard metric 'fails' got worse (22.375 -> 22.625) |

## random (results/compare_toy/random_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.161 | 0.161 | -0.0002 | 0.0000 | no | guard metric 'fails' got worse (27.000 -> 27.125) |
| rand1 | scale_param | 0.161 | 0.163 | -0.0018 | 0.0003 | no | guard metric 'fails' got worse (27.000 -> 27.625) |
| rand2 | scale_param | 0.161 | 0.161 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand3 | scale_param | 0.161 | 0.148 | +0.0132 | 0.0009 | yes |  |
| rand4 | scale_param | 0.148 | 0.149 | -0.0013 | 0.0000 | no | guard metric 'fails' got worse (25.500 -> 25.625) |
| rand5 | scale_param | 0.148 | 0.125 | +0.0225 | 0.0012 | yes |  |
| rand6 | scale_param | 0.125 | 0.134 | -0.0087 | 0.0007 | no | guard metric 'fails' got worse (21.125 -> 22.375) |
| rand7 | scale_param | 0.125 | 0.126 | -0.0010 | 0.0007 | no | guard metric 'fails' got worse (21.125 -> 21.250) |
| rand8 | scale_param | 0.125 | 0.121 | +0.0041 | 0.0022 | yes |  |
| rand9 | scale_param | 0.121 | 0.117 | +0.0040 | 0.0004 | yes |  |
| rand10 | scale_param | 0.117 | 0.115 | +0.0024 | 0.0014 | yes |  |
| rand11 | scale_param | 0.115 | 0.108 | +0.0072 | 0.0008 | yes |  |
| rand12 | scale_param | 0.108 | 0.106 | +0.0014 | 0.0002 | no | gain not larger than noise |
| rand13 | scale_param | 0.108 | 0.107 | +0.0004 | 0.0001 | no | gain not larger than noise |
| rand14 | scale_param | 0.108 | 0.110 | -0.0019 | 0.0002 | no | guard metric 'fails' got worse (15.625 -> 15.750) |
| rand15 | scale_param | 0.108 | 0.111 | -0.0029 | 0.0002 | no | guard metric 'fails' got worse (15.625 -> 15.875) |
| rand16 | scale_param | 0.108 | 0.108 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand17 | scale_param | 0.108 | 0.118 | -0.0099 | 0.0017 | no | guard metric 'fails' got worse (15.625 -> 18.750) |
| rand18 | scale_param | 0.108 | 0.109 | -0.0010 | 0.0002 | no | got worse |
| rand19 | scale_param | 0.108 | 0.108 | -0.0005 | 0.0001 | no | got worse |
| rand20 | scale_param | 0.108 | 0.107 | +0.0004 | 0.0001 | no | gain not larger than noise |
| rand21 | scale_param | 0.108 | 0.110 | -0.0018 | 0.0003 | no | got worse |
| rand22 | scale_param | 0.108 | 0.107 | +0.0007 | 0.0002 | no | gain not larger than noise |
| rand23 | scale_param | 0.108 | 0.105 | +0.0026 | 0.0002 | yes |  |
| rand24 | scale_param | 0.105 | 0.105 | +0.0005 | 0.0001 | no | guard metric 'fails' got worse (14.875 -> 15.375) |
| rand25 | scale_param | 0.105 | 0.109 | -0.0036 | 0.0012 | no | guard metric 'fails' got worse (14.875 -> 15.875) |
| rand26 | scale_param | 0.105 | 0.111 | -0.0057 | 0.0003 | no | guard metric 'fails' got worse (14.875 -> 16.125) |
| rand27 | scale_param | 0.105 | 0.105 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand28 | scale_param | 0.105 | 0.109 | -0.0033 | 0.0002 | no | guard metric 'fails' got worse (14.875 -> 15.375) |
| rand29 | scale_param | 0.105 | 0.105 | -0.0000 | 0.0001 | no | got worse |

## random_weak (results/compare_toy/random_weak_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.163 | 0.188 | -0.0253 | 0.0029 | no |  |
| rand1 | scale_param | 0.163 | 0.171 | -0.0081 | 0.0005 | no |  |
| rand2 | scale_param | 0.163 | 0.165 | -0.0024 | 0.0008 | no |  |
| rand3 | scale_param | 0.163 | 0.164 | -0.0017 | 0.0001 | no |  |
| rand4 | scale_param | 0.163 | 0.163 | -0.0000 | 0.0000 | no |  |
| rand5 | scale_param | 0.163 | 0.170 | -0.0071 | 0.0013 | no |  |
| rand6 | scale_param | 0.163 | 0.163 | -0.0000 | 0.0000 | no |  |
| rand7 | scale_param | 0.163 | 0.161 | +0.0022 | 0.0002 | yes |  |
| rand8 | scale_param | 0.161 | 0.160 | +0.0008 | 0.0000 | yes |  |
| rand9 | scale_param | 0.160 | 0.159 | +0.0003 | 0.0000 | yes |  |
| rand10 | scale_param | 0.159 | 0.157 | +0.0025 | 0.0002 | yes |  |
| rand11 | scale_param | 0.157 | 0.158 | -0.0014 | 0.0002 | no |  |
| rand12 | scale_param | 0.157 | 0.157 | -0.0004 | 0.0000 | no |  |
| rand13 | scale_param | 0.157 | 0.157 | +0.0002 | 0.0000 | yes |  |
| rand14 | scale_param | 0.157 | 0.157 | -0.0000 | 0.0000 | no |  |
| rand15 | scale_param | 0.157 | 0.167 | -0.0105 | 0.0033 | no |  |
| rand16 | scale_param | 0.157 | 0.147 | +0.0097 | 0.0006 | yes |  |
| rand17 | scale_param | 0.147 | 0.171 | -0.0236 | 0.0007 | no |  |
| rand18 | scale_param | 0.147 | 0.147 | -0.0000 | 0.0000 | no |  |
| rand19 | scale_param | 0.147 | 0.148 | -0.0013 | 0.0001 | no |  |
| rand20 | scale_param | 0.147 | 0.147 | +0.0004 | 0.0001 | yes |  |
| rand21 | scale_param | 0.147 | 0.146 | +0.0003 | 0.0001 | yes |  |
| rand22 | scale_param | 0.146 | 0.163 | -0.0169 | 0.0005 | no |  |
| rand23 | scale_param | 0.146 | 0.153 | -0.0070 | 0.0003 | no |  |
| rand24 | scale_param | 0.146 | 0.146 | +0.0003 | 0.0002 | yes |  |
| rand25 | scale_param | 0.146 | 0.146 | -0.0001 | 0.0000 | no |  |
| rand26 | scale_param | 0.146 | 0.146 | +0.0005 | 0.0002 | yes |  |
| rand27 | scale_param | 0.146 | 0.134 | +0.0114 | 0.0014 | yes |  |
| rand28 | scale_param | 0.134 | 0.135 | -0.0012 | 0.0032 | no |  |
| rand29 | scale_param | 0.134 | 0.128 | +0.0064 | 0.0011 | yes |  |

## random_weak (results/compare_toy/random_weak_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.160 | 0.160 | +0.0000 | 0.0000 | yes |  |
| rand1 | scale_param | 0.160 | 0.162 | -0.0015 | 0.0002 | no |  |
| rand2 | scale_param | 0.160 | 0.160 | +0.0001 | 0.0000 | yes |  |
| rand3 | scale_param | 0.160 | 0.160 | -0.0003 | 0.0003 | no |  |
| rand4 | scale_param | 0.160 | 0.157 | +0.0027 | 0.0001 | yes |  |
| rand5 | scale_param | 0.157 | 0.156 | +0.0019 | 0.0001 | yes |  |
| rand6 | scale_param | 0.156 | 0.176 | -0.0207 | 0.0006 | no |  |
| rand7 | scale_param | 0.156 | 0.155 | +0.0002 | 0.0000 | yes |  |
| rand8 | scale_param | 0.155 | 0.184 | -0.0285 | 0.0019 | no |  |
| rand9 | scale_param | 0.155 | 0.248 | -0.0930 | 0.0018 | no |  |
| rand10 | scale_param | 0.155 | 0.159 | -0.0032 | 0.0002 | no |  |
| rand11 | scale_param | 0.155 | 0.155 | -0.0000 | 0.0000 | no |  |
| rand12 | scale_param | 0.155 | 0.157 | -0.0018 | 0.0001 | no |  |
| rand13 | scale_param | 0.155 | 0.154 | +0.0018 | 0.0005 | yes |  |
| rand14 | scale_param | 0.154 | 0.188 | -0.0346 | 0.0011 | no |  |
| rand15 | scale_param | 0.154 | 0.154 | -0.0000 | 0.0000 | no |  |
| rand16 | scale_param | 0.154 | 0.155 | -0.0012 | 0.0001 | no |  |
| rand17 | scale_param | 0.154 | 0.155 | -0.0018 | 0.0001 | no |  |
| rand18 | scale_param | 0.154 | 0.154 | -0.0000 | 0.0000 | no |  |
| rand19 | scale_param | 0.154 | 0.341 | -0.1872 | 0.0039 | no |  |
| rand20 | scale_param | 0.154 | 0.154 | -0.0002 | 0.0000 | no |  |
| rand21 | scale_param | 0.154 | 0.152 | +0.0015 | 0.0001 | yes |  |
| rand22 | scale_param | 0.152 | 0.152 | -0.0000 | 0.0000 | no |  |
| rand23 | scale_param | 0.152 | 0.154 | -0.0023 | 0.0001 | no |  |
| rand24 | scale_param | 0.152 | 0.153 | -0.0010 | 0.0002 | no |  |
| rand25 | scale_param | 0.152 | 0.150 | +0.0017 | 0.0001 | yes |  |
| rand26 | scale_param | 0.150 | 0.138 | +0.0122 | 0.0009 | yes |  |
| rand27 | scale_param | 0.138 | 0.138 | +0.0000 | 0.0000 | yes |  |
| rand28 | scale_param | 0.138 | 0.142 | -0.0035 | 0.0004 | no |  |
| rand29 | scale_param | 0.138 | 0.140 | -0.0016 | 0.0001 | no |  |

## random_weak (results/compare_toy/random_weak_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.164 | 0.242 | -0.0784 | 0.0015 | no |  |
| rand1 | scale_param | 0.164 | 0.163 | +0.0014 | 0.0001 | yes |  |
| rand2 | scale_param | 0.163 | 0.162 | +0.0010 | 0.0000 | yes |  |
| rand3 | scale_param | 0.162 | 0.351 | -0.1893 | 0.0028 | no |  |
| rand4 | scale_param | 0.162 | 0.162 | +0.0000 | 0.0000 | yes |  |
| rand5 | scale_param | 0.162 | 0.160 | +0.0014 | 0.0001 | yes |  |
| rand6 | scale_param | 0.160 | 0.172 | -0.0121 | 0.0002 | no |  |
| rand7 | scale_param | 0.160 | 0.153 | +0.0072 | 0.0002 | yes |  |
| rand8 | scale_param | 0.153 | 0.146 | +0.0075 | 0.0005 | yes |  |
| rand9 | scale_param | 0.146 | 0.146 | +0.0001 | 0.0000 | yes |  |
| rand10 | scale_param | 0.146 | 0.146 | -0.0000 | 0.0000 | no |  |
| rand11 | scale_param | 0.146 | 0.147 | -0.0017 | 0.0002 | no |  |
| rand12 | scale_param | 0.146 | 0.132 | +0.0133 | 0.0006 | yes |  |
| rand13 | scale_param | 0.132 | 0.133 | -0.0012 | 0.0001 | no |  |
| rand14 | scale_param | 0.132 | 0.122 | +0.0102 | 0.0008 | yes |  |
| rand15 | scale_param | 0.122 | 0.124 | -0.0023 | 0.0030 | no |  |
| rand16 | scale_param | 0.122 | 0.122 | -0.0000 | 0.0000 | no |  |
| rand17 | scale_param | 0.122 | 0.121 | +0.0008 | 0.0001 | yes |  |
| rand18 | scale_param | 0.121 | 0.121 | -0.0000 | 0.0000 | no |  |
| rand19 | scale_param | 0.121 | 0.121 | -0.0000 | 0.0000 | no |  |
| rand20 | scale_param | 0.121 | 0.121 | +0.0000 | 0.0000 | yes |  |
| rand21 | scale_param | 0.121 | 0.121 | -0.0000 | 0.0000 | no |  |
| rand22 | scale_param | 0.121 | 0.122 | -0.0009 | 0.0001 | no |  |
| rand23 | scale_param | 0.121 | 0.120 | +0.0008 | 0.0003 | yes |  |
| rand24 | scale_param | 0.120 | 0.125 | -0.0047 | 0.0015 | no |  |
| rand25 | scale_param | 0.120 | 0.120 | +0.0006 | 0.0001 | yes |  |
| rand26 | scale_param | 0.120 | 0.132 | -0.0117 | 0.0011 | no |  |
| rand27 | scale_param | 0.120 | 0.120 | -0.0000 | 0.0000 | no |  |
| rand28 | scale_param | 0.120 | 0.120 | -0.0005 | 0.0002 | no |  |
| rand29 | scale_param | 0.120 | 0.117 | +0.0031 | 0.0007 | yes |  |

## random_weak (results/compare_toy/random_weak_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.161 | 0.147 | +0.0141 | 0.0007 | yes |  |
| rand1 | scale_param | 0.147 | 0.147 | -0.0000 | 0.0000 | no |  |
| rand2 | scale_param | 0.147 | 0.147 | +0.0004 | 0.0000 | yes |  |
| rand3 | scale_param | 0.147 | 0.147 | +0.0000 | 0.0000 | yes |  |
| rand4 | scale_param | 0.147 | 0.145 | +0.0022 | 0.0004 | yes |  |
| rand5 | scale_param | 0.145 | 0.145 | -0.0000 | 0.0000 | no |  |
| rand6 | scale_param | 0.145 | 0.145 | -0.0001 | 0.0000 | no |  |
| rand7 | scale_param | 0.145 | 0.145 | +0.0001 | 0.0000 | yes |  |
| rand8 | scale_param | 0.145 | 0.150 | -0.0052 | 0.0003 | no |  |
| rand9 | scale_param | 0.145 | 0.141 | +0.0035 | 0.0002 | yes |  |
| rand10 | scale_param | 0.141 | 0.133 | +0.0082 | 0.0029 | yes |  |
| rand11 | scale_param | 0.133 | 0.137 | -0.0039 | 0.0008 | no |  |
| rand12 | scale_param | 0.133 | 0.130 | +0.0026 | 0.0002 | yes |  |
| rand13 | scale_param | 0.130 | 0.132 | -0.0013 | 0.0001 | no |  |
| rand14 | scale_param | 0.130 | 0.131 | -0.0011 | 0.0002 | no |  |
| rand15 | scale_param | 0.130 | 0.118 | +0.0122 | 0.0024 | yes |  |
| rand16 | scale_param | 0.118 | 0.119 | -0.0007 | 0.0001 | no |  |
| rand17 | scale_param | 0.118 | 0.119 | -0.0007 | 0.0017 | no |  |
| rand18 | scale_param | 0.118 | 0.118 | +0.0001 | 0.0002 | yes |  |
| rand19 | scale_param | 0.118 | 0.118 | -0.0001 | 0.0001 | no |  |
| rand20 | scale_param | 0.118 | 0.118 | -0.0000 | 0.0000 | no |  |
| rand21 | scale_param | 0.118 | 0.118 | +0.0004 | 0.0002 | yes |  |
| rand22 | scale_param | 0.118 | 0.121 | -0.0028 | 0.0030 | no |  |
| rand23 | scale_param | 0.118 | 0.124 | -0.0067 | 0.0019 | no |  |
| rand24 | scale_param | 0.118 | 0.118 | -0.0001 | 0.0001 | no |  |
| rand25 | scale_param | 0.118 | 0.125 | -0.0076 | 0.0028 | no |  |
| rand26 | scale_param | 0.118 | 0.120 | -0.0022 | 0.0007 | no |  |
| rand27 | scale_param | 0.118 | 0.120 | -0.0020 | 0.0005 | no |  |
| rand28 | scale_param | 0.118 | 0.118 | +0.0000 | 0.0000 | yes |  |
| rand29 | scale_param | 0.118 | 0.118 | -0.0003 | 0.0002 | no |  |

## random_weak (results/compare_toy/random_weak_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.164 | 0.164 | -0.0001 | 0.0000 | no |  |
| rand1 | scale_param | 0.164 | 0.219 | -0.0552 | 0.0015 | no |  |
| rand2 | scale_param | 0.164 | 0.164 | -0.0006 | 0.0000 | no |  |
| rand3 | scale_param | 0.164 | 0.164 | -0.0006 | 0.0001 | no |  |
| rand4 | scale_param | 0.164 | 0.164 | -0.0003 | 0.0000 | no |  |
| rand5 | scale_param | 0.164 | 0.164 | -0.0000 | 0.0000 | no |  |
| rand6 | scale_param | 0.164 | 0.152 | +0.0116 | 0.0011 | yes |  |
| rand7 | scale_param | 0.152 | 0.170 | -0.0183 | 0.0025 | no |  |
| rand8 | scale_param | 0.152 | 0.155 | -0.0033 | 0.0004 | no |  |
| rand9 | scale_param | 0.152 | 0.152 | -0.0002 | 0.0001 | no |  |
| rand10 | scale_param | 0.152 | 0.160 | -0.0075 | 0.0007 | no |  |
| rand11 | scale_param | 0.152 | 0.163 | -0.0114 | 0.0009 | no |  |
| rand12 | scale_param | 0.152 | 0.152 | +0.0000 | 0.0000 | yes |  |
| rand13 | scale_param | 0.152 | 0.136 | +0.0162 | 0.0013 | yes |  |
| rand14 | scale_param | 0.136 | 0.166 | -0.0296 | 0.0011 | no |  |
| rand15 | scale_param | 0.136 | 0.133 | +0.0033 | 0.0002 | yes |  |
| rand16 | scale_param | 0.133 | 0.131 | +0.0022 | 0.0002 | yes |  |
| rand17 | scale_param | 0.131 | 0.129 | +0.0010 | 0.0000 | yes |  |
| rand18 | scale_param | 0.129 | 0.129 | +0.0002 | 0.0001 | yes |  |
| rand19 | scale_param | 0.129 | 0.130 | -0.0010 | 0.0001 | no |  |
| rand20 | scale_param | 0.129 | 0.130 | -0.0011 | 0.0002 | no |  |
| rand21 | scale_param | 0.129 | 0.129 | +0.0000 | 0.0000 | yes |  |
| rand22 | scale_param | 0.129 | 0.129 | -0.0002 | 0.0000 | no |  |
| rand23 | scale_param | 0.129 | 0.120 | +0.0090 | 0.0027 | yes |  |
| rand24 | scale_param | 0.120 | 0.121 | -0.0009 | 0.0001 | no |  |
| rand25 | scale_param | 0.120 | 0.116 | +0.0038 | 0.0013 | yes |  |
| rand26 | scale_param | 0.116 | 0.117 | -0.0003 | 0.0001 | no |  |
| rand27 | scale_param | 0.116 | 0.119 | -0.0025 | 0.0005 | no |  |
| rand28 | scale_param | 0.116 | 0.119 | -0.0030 | 0.0005 | no |  |
| rand29 | scale_param | 0.116 | 0.116 | +0.0001 | 0.0001 | yes |  |

## random_weak (results/compare_toy/random_weak_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.161 | 0.164 | -0.0028 | 0.0001 | no |  |
| rand1 | scale_param | 0.161 | 0.161 | -0.0000 | 0.0000 | no |  |
| rand2 | scale_param | 0.161 | 0.196 | -0.0351 | 0.0013 | no |  |
| rand3 | scale_param | 0.161 | 0.159 | +0.0018 | 0.0002 | yes |  |
| rand4 | scale_param | 0.159 | 0.147 | +0.0127 | 0.0005 | yes |  |
| rand5 | scale_param | 0.147 | 0.147 | -0.0003 | 0.0002 | no |  |
| rand6 | scale_param | 0.147 | 0.158 | -0.0116 | 0.0012 | no |  |
| rand7 | scale_param | 0.147 | 0.157 | -0.0107 | 0.0003 | no |  |
| rand8 | scale_param | 0.147 | 0.147 | +0.0000 | 0.0000 | yes |  |
| rand9 | scale_param | 0.147 | 0.146 | +0.0004 | 0.0000 | yes |  |
| rand10 | scale_param | 0.146 | 0.174 | -0.0280 | 0.0017 | no |  |
| rand11 | scale_param | 0.146 | 0.146 | -0.0002 | 0.0000 | no |  |
| rand12 | scale_param | 0.146 | 0.146 | -0.0001 | 0.0000 | no |  |
| rand13 | scale_param | 0.146 | 0.147 | -0.0005 | 0.0000 | no |  |
| rand14 | scale_param | 0.146 | 0.207 | -0.0607 | 0.0029 | no |  |
| rand15 | scale_param | 0.146 | 0.144 | +0.0025 | 0.0004 | yes |  |
| rand16 | scale_param | 0.144 | 0.144 | -0.0001 | 0.0000 | no |  |
| rand17 | scale_param | 0.144 | 0.207 | -0.0634 | 0.0014 | no |  |
| rand18 | scale_param | 0.144 | 0.144 | +0.0000 | 0.0000 | yes |  |
| rand19 | scale_param | 0.144 | 0.145 | -0.0009 | 0.0001 | no |  |
| rand20 | scale_param | 0.144 | 0.144 | -0.0002 | 0.0000 | no |  |
| rand21 | scale_param | 0.144 | 0.135 | +0.0085 | 0.0004 | yes |  |
| rand22 | scale_param | 0.135 | 0.135 | -0.0000 | 0.0000 | no |  |
| rand23 | scale_param | 0.135 | 0.134 | +0.0013 | 0.0002 | yes |  |
| rand24 | scale_param | 0.134 | 0.153 | -0.0193 | 0.0007 | no |  |
| rand25 | scale_param | 0.134 | 0.126 | +0.0082 | 0.0006 | yes |  |
| rand26 | scale_param | 0.126 | 0.126 | +0.0002 | 0.0000 | yes |  |
| rand27 | scale_param | 0.126 | 0.136 | -0.0103 | 0.0005 | no |  |
| rand28 | scale_param | 0.126 | 0.125 | +0.0006 | 0.0001 | yes |  |
| rand29 | scale_param | 0.125 | 0.125 | -0.0000 | 0.0000 | no |  |

## random_weak (results/compare_toy/random_weak_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.163 | 0.163 | -0.0000 | 0.0000 | no |  |
| rand1 | scale_param | 0.163 | 0.205 | -0.0420 | 0.0021 | no |  |
| rand2 | scale_param | 0.163 | 0.163 | +0.0001 | 0.0000 | yes |  |
| rand3 | scale_param | 0.163 | 0.163 | +0.0000 | 0.0000 | yes |  |
| rand4 | scale_param | 0.163 | 0.160 | +0.0029 | 0.0003 | yes |  |
| rand5 | scale_param | 0.160 | 0.160 | +0.0000 | 0.0000 | yes |  |
| rand6 | scale_param | 0.160 | 0.143 | +0.0162 | 0.0013 | yes |  |
| rand7 | scale_param | 0.143 | 0.144 | -0.0002 | 0.0001 | no |  |
| rand8 | scale_param | 0.143 | 0.151 | -0.0077 | 0.0005 | no |  |
| rand9 | scale_param | 0.143 | 0.144 | -0.0001 | 0.0000 | no |  |
| rand10 | scale_param | 0.143 | 0.150 | -0.0065 | 0.0006 | no |  |
| rand11 | scale_param | 0.143 | 0.143 | +0.0001 | 0.0000 | yes |  |
| rand12 | scale_param | 0.143 | 0.141 | +0.0026 | 0.0008 | yes |  |
| rand13 | scale_param | 0.141 | 0.143 | -0.0020 | 0.0001 | no |  |
| rand14 | scale_param | 0.141 | 0.140 | +0.0003 | 0.0001 | yes |  |
| rand15 | scale_param | 0.140 | 0.141 | -0.0008 | 0.0001 | no |  |
| rand16 | scale_param | 0.140 | 0.142 | -0.0016 | 0.0000 | no |  |
| rand17 | scale_param | 0.140 | 0.140 | +0.0002 | 0.0000 | yes |  |
| rand18 | scale_param | 0.140 | 0.140 | -0.0000 | 0.0002 | no |  |
| rand19 | scale_param | 0.140 | 0.140 | +0.0005 | 0.0001 | yes |  |
| rand20 | scale_param | 0.140 | 0.153 | -0.0130 | 0.0004 | no |  |
| rand21 | scale_param | 0.140 | 0.140 | +0.0001 | 0.0000 | yes |  |
| rand22 | scale_param | 0.140 | 0.141 | -0.0012 | 0.0002 | no |  |
| rand23 | scale_param | 0.140 | 0.135 | +0.0051 | 0.0007 | yes |  |
| rand24 | scale_param | 0.135 | 0.135 | +0.0001 | 0.0000 | yes |  |
| rand25 | scale_param | 0.135 | 0.135 | +0.0000 | 0.0000 | yes |  |
| rand26 | scale_param | 0.135 | 0.135 | -0.0000 | 0.0000 | no |  |
| rand27 | scale_param | 0.135 | 0.135 | -0.0000 | 0.0000 | no |  |
| rand28 | scale_param | 0.135 | 0.191 | -0.0563 | 0.0020 | no |  |
| rand29 | scale_param | 0.135 | 0.134 | +0.0005 | 0.0001 | yes |  |

## random_weak (results/compare_toy/random_weak_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.162 | 0.149 | +0.0130 | 0.0010 | yes |  |
| rand1 | scale_param | 0.149 | 0.149 | -0.0000 | 0.0000 | no |  |
| rand2 | scale_param | 0.149 | 0.150 | -0.0011 | 0.0000 | no |  |
| rand3 | scale_param | 0.149 | 0.136 | +0.0127 | 0.0020 | yes |  |
| rand4 | scale_param | 0.136 | 0.136 | +0.0000 | 0.0000 | yes |  |
| rand5 | scale_param | 0.136 | 0.128 | +0.0081 | 0.0002 | yes |  |
| rand6 | scale_param | 0.128 | 0.127 | +0.0014 | 0.0000 | yes |  |
| rand7 | scale_param | 0.127 | 0.127 | +0.0000 | 0.0000 | yes |  |
| rand8 | scale_param | 0.127 | 0.126 | +0.0004 | 0.0001 | yes |  |
| rand9 | scale_param | 0.126 | 0.128 | -0.0019 | 0.0004 | no |  |
| rand10 | scale_param | 0.126 | 0.126 | -0.0001 | 0.0001 | no |  |
| rand11 | scale_param | 0.126 | 0.174 | -0.0477 | 0.0079 | no |  |
| rand12 | scale_param | 0.126 | 0.126 | -0.0000 | 0.0000 | no |  |
| rand13 | scale_param | 0.126 | 0.123 | +0.0029 | 0.0021 | yes |  |
| rand14 | scale_param | 0.123 | 0.123 | -0.0000 | 0.0000 | no |  |
| rand15 | scale_param | 0.123 | 0.119 | +0.0041 | 0.0004 | yes |  |
| rand16 | scale_param | 0.119 | 0.122 | -0.0026 | 0.0021 | no |  |
| rand17 | scale_param | 0.119 | 0.138 | -0.0184 | 0.0020 | no |  |
| rand18 | scale_param | 0.119 | 0.114 | +0.0049 | 0.0008 | yes |  |
| rand19 | scale_param | 0.114 | 0.115 | -0.0009 | 0.0001 | no |  |
| rand20 | scale_param | 0.114 | 0.114 | +0.0002 | 0.0000 | yes |  |
| rand21 | scale_param | 0.114 | 0.115 | -0.0014 | 0.0003 | no |  |
| rand22 | scale_param | 0.114 | 0.114 | -0.0002 | 0.0003 | no |  |
| rand23 | scale_param | 0.114 | 0.114 | +0.0000 | 0.0000 | yes |  |
| rand24 | scale_param | 0.114 | 0.114 | -0.0004 | 0.0004 | no |  |
| rand25 | scale_param | 0.114 | 0.114 | -0.0004 | 0.0001 | no |  |
| rand26 | scale_param | 0.114 | 0.115 | -0.0010 | 0.0004 | no |  |
| rand27 | scale_param | 0.114 | 0.115 | -0.0007 | 0.0000 | no |  |
| rand28 | scale_param | 0.114 | 0.114 | +0.0001 | 0.0000 | yes |  |
| rand29 | scale_param | 0.114 | 0.114 | -0.0000 | 0.0001 | no |  |

## random_weak (results/compare_toy/random_weak_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.162 | 0.199 | -0.0370 | 0.0006 | no |  |
| rand1 | scale_param | 0.162 | 0.157 | +0.0047 | 0.0001 | yes |  |
| rand2 | scale_param | 0.157 | 0.157 | +0.0001 | 0.0001 | yes |  |
| rand3 | scale_param | 0.157 | 0.157 | +0.0001 | 0.0000 | yes |  |
| rand4 | scale_param | 0.157 | 0.157 | +0.0001 | 0.0000 | yes |  |
| rand5 | scale_param | 0.157 | 0.250 | -0.0925 | 0.0024 | no |  |
| rand6 | scale_param | 0.157 | 0.157 | +0.0004 | 0.0000 | yes |  |
| rand7 | scale_param | 0.157 | 0.161 | -0.0042 | 0.0005 | no |  |
| rand8 | scale_param | 0.157 | 0.157 | -0.0003 | 0.0000 | no |  |
| rand9 | scale_param | 0.157 | 0.156 | +0.0006 | 0.0000 | yes |  |
| rand10 | scale_param | 0.156 | 0.156 | -0.0004 | 0.0002 | no |  |
| rand11 | scale_param | 0.156 | 0.145 | +0.0112 | 0.0003 | yes |  |
| rand12 | scale_param | 0.145 | 0.255 | -0.1101 | 0.0031 | no |  |
| rand13 | scale_param | 0.145 | 0.145 | +0.0000 | 0.0000 | yes |  |
| rand14 | scale_param | 0.145 | 0.145 | +0.0003 | 0.0000 | yes |  |
| rand15 | scale_param | 0.145 | 0.144 | +0.0005 | 0.0003 | yes |  |
| rand16 | scale_param | 0.144 | 0.144 | -0.0001 | 0.0000 | no |  |
| rand17 | scale_param | 0.144 | 0.179 | -0.0347 | 0.0014 | no |  |
| rand18 | scale_param | 0.144 | 0.138 | +0.0056 | 0.0004 | yes |  |
| rand19 | scale_param | 0.138 | 0.143 | -0.0049 | 0.0013 | no |  |
| rand20 | scale_param | 0.138 | 0.138 | +0.0003 | 0.0000 | yes |  |
| rand21 | scale_param | 0.138 | 0.138 | -0.0001 | 0.0000 | no |  |
| rand22 | scale_param | 0.138 | 0.138 | +0.0000 | 0.0000 | yes |  |
| rand23 | scale_param | 0.138 | 0.138 | -0.0001 | 0.0000 | no |  |
| rand24 | scale_param | 0.138 | 0.139 | -0.0007 | 0.0003 | no |  |
| rand25 | scale_param | 0.138 | 0.138 | -0.0000 | 0.0000 | no |  |
| rand26 | scale_param | 0.138 | 0.138 | +0.0002 | 0.0001 | yes |  |
| rand27 | scale_param | 0.138 | 0.135 | +0.0025 | 0.0003 | yes |  |
| rand28 | scale_param | 0.135 | 0.136 | -0.0002 | 0.0000 | no |  |
| rand29 | scale_param | 0.135 | 0.136 | -0.0003 | 0.0004 | no |  |

## random_weak (results/compare_toy/random_weak_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.161 | 0.161 | -0.0002 | 0.0000 | no |  |
| rand1 | scale_param | 0.161 | 0.163 | -0.0018 | 0.0003 | no |  |
| rand2 | scale_param | 0.161 | 0.161 | +0.0000 | 0.0000 | yes |  |
| rand3 | scale_param | 0.161 | 0.148 | +0.0132 | 0.0009 | yes |  |
| rand4 | scale_param | 0.148 | 0.149 | -0.0013 | 0.0000 | no |  |
| rand5 | scale_param | 0.148 | 0.125 | +0.0225 | 0.0012 | yes |  |
| rand6 | scale_param | 0.125 | 0.134 | -0.0087 | 0.0007 | no |  |
| rand7 | scale_param | 0.125 | 0.126 | -0.0010 | 0.0007 | no |  |
| rand8 | scale_param | 0.125 | 0.121 | +0.0041 | 0.0022 | yes |  |
| rand9 | scale_param | 0.121 | 0.117 | +0.0040 | 0.0004 | yes |  |
| rand10 | scale_param | 0.117 | 0.115 | +0.0024 | 0.0014 | yes |  |
| rand11 | scale_param | 0.115 | 0.108 | +0.0072 | 0.0008 | yes |  |
| rand12 | scale_param | 0.108 | 0.106 | +0.0014 | 0.0002 | yes |  |
| rand13 | scale_param | 0.106 | 0.106 | +0.0003 | 0.0001 | yes |  |
| rand14 | scale_param | 0.106 | 0.107 | -0.0011 | 0.0002 | no |  |
| rand15 | scale_param | 0.106 | 0.108 | -0.0023 | 0.0001 | no |  |
| rand16 | scale_param | 0.106 | 0.106 | +0.0000 | 0.0000 | yes |  |
| rand17 | scale_param | 0.106 | 0.115 | -0.0087 | 0.0016 | no |  |
| rand18 | scale_param | 0.106 | 0.107 | -0.0007 | 0.0002 | no |  |
| rand19 | scale_param | 0.106 | 0.107 | -0.0005 | 0.0001 | no |  |
| rand20 | scale_param | 0.106 | 0.106 | +0.0004 | 0.0001 | yes |  |
| rand21 | scale_param | 0.106 | 0.107 | -0.0018 | 0.0003 | no |  |
| rand22 | scale_param | 0.106 | 0.105 | +0.0003 | 0.0001 | yes |  |
| rand23 | scale_param | 0.105 | 0.104 | +0.0016 | 0.0002 | yes |  |
| rand24 | scale_param | 0.104 | 0.103 | +0.0007 | 0.0001 | yes |  |
| rand25 | scale_param | 0.103 | 0.106 | -0.0029 | 0.0012 | no |  |
| rand26 | scale_param | 0.103 | 0.107 | -0.0040 | 0.0004 | no |  |
| rand27 | scale_param | 0.103 | 0.103 | -0.0000 | 0.0000 | no |  |
| rand28 | scale_param | 0.103 | 0.105 | -0.0022 | 0.0002 | no |  |
| rand29 | scale_param | 0.103 | 0.103 | -0.0000 | 0.0000 | no |  |

## v1_bestof (results/compare_toy/v1_bestof_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.163 | 0.313 | -0.1503 | 0.0027 | no | guard metric 'fails' got worse (29.125 -> 40.000) |
| c2 | bundle | 0.163 | 0.088 | +0.0743 | 0.0040 | yes |  |
| c3 | scale_output | 0.088 | 0.202 | -0.1136 | 0.0029 | no | guard metric 'fails' got worse (9.750 -> 15.875) |
| c4 | fit_output_map | 0.088 | 0.070 | +0.0182 | 0.0016 | yes |  |
| c5 | scale_param | 0.070 | 0.706 | -0.6359 | 0.0053 | no | guard metric 'fails' got worse (5.625 -> 40.000) |
| scale_output:k=4.0 | scale_output | 0.070 | 0.028 | +0.0425 | 0.0022 | yes |  |

## v1_bestof (results/compare_toy/v1_bestof_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.160 | 0.315 | -0.1548 | 0.0043 | no | guard metric 'fails' got worse (28.375 -> 40.000) |
| c2 | bundle | 0.160 | 0.087 | +0.0729 | 0.0053 | yes |  |
| c3 | scale_output | 0.087 | 0.203 | -0.1158 | 0.0034 | no | guard metric 'fails' got worse (9.500 -> 16.750) |
| c4 | fit_output_map | 0.087 | 0.067 | +0.0201 | 0.0023 | yes |  |
| c5 | scale_param | 0.067 | 0.709 | -0.6417 | 0.0054 | no | guard metric 'fails' got worse (5.375 -> 40.000) |
| scale_output:k=4.0 | scale_output | 0.067 | 0.026 | +0.0410 | 0.0019 | yes |  |

## v1_bestof (results/compare_toy/v1_bestof_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.164 | 0.315 | -0.1512 | 0.0052 | no | guard metric 'fails' got worse (28.875 -> 40.000) |
| c2 | bundle | 0.164 | 0.090 | +0.0742 | 0.0071 | yes |  |
| c3 | scale_output | 0.090 | 0.206 | -0.1157 | 0.0033 | no | guard metric 'fails' got worse (10.250 -> 17.500) |
| c4 | fit_output_map | 0.090 | 0.071 | +0.0188 | 0.0019 | yes |  |
| c5 | scale_param | 0.071 | 0.709 | -0.6382 | 0.0041 | no | guard metric 'fails' got worse (6.500 -> 40.000) |
| scale_output:k=4.0 | scale_output | 0.071 | 0.026 | +0.0447 | 0.0029 | yes |  |

## v1_bestof (results/compare_toy/v1_bestof_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.161 | 0.314 | -0.1522 | 0.0048 | no | guard metric 'fails' got worse (28.250 -> 40.000) |
| c2 | bundle | 0.161 | 0.087 | +0.0743 | 0.0078 | yes |  |
| c3 | scale_output | 0.087 | 0.203 | -0.1161 | 0.0031 | no | guard metric 'fails' got worse (10.125 -> 17.500) |
| c4 | fit_output_map | 0.087 | 0.068 | +0.0188 | 0.0033 | yes |  |
| c5 | scale_param | 0.068 | 0.707 | -0.6391 | 0.0047 | no | guard metric 'fails' got worse (5.000 -> 40.000) |
| scale_output:k=4.0 | scale_output | 0.068 | 0.027 | +0.0416 | 0.0025 | yes |  |

## v1_bestof (results/compare_toy/v1_bestof_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.164 | 0.313 | -0.1496 | 0.0030 | no | guard metric 'fails' got worse (29.500 -> 40.000) |
| c2 | bundle | 0.164 | 0.091 | +0.0729 | 0.0053 | yes |  |
| c3 | scale_output | 0.091 | 0.207 | -0.1160 | 0.0042 | no | guard metric 'fails' got worse (11.375 -> 17.750) |
| c4 | fit_output_map | 0.091 | 0.072 | +0.0187 | 0.0024 | yes |  |
| c5 | scale_param | 0.072 | 0.706 | -0.6336 | 0.0031 | no | guard metric 'fails' got worse (6.125 -> 40.000) |
| scale_output:k=4.0 | scale_output | 0.072 | 0.028 | +0.0446 | 0.0024 | yes |  |

## v1_bestof (results/compare_toy/v1_bestof_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.161 | 0.317 | -0.1560 | 0.0030 | no | guard metric 'fails' got worse (28.250 -> 40.000) |
| c2 | bundle | 0.161 | 0.085 | +0.0761 | 0.0056 | yes |  |
| c3 | scale_output | 0.085 | 0.201 | -0.1164 | 0.0039 | no | guard metric 'fails' got worse (8.500 -> 15.875) |
| c4 | fit_output_map | 0.085 | 0.067 | +0.0177 | 0.0024 | yes |  |
| c5 | scale_param | 0.067 | 0.709 | -0.6419 | 0.0043 | no | guard metric 'fails' got worse (5.375 -> 40.000) |
| scale_output:k=4.0 | scale_output | 0.067 | 0.026 | +0.0412 | 0.0028 | yes |  |

## v1_bestof (results/compare_toy/v1_bestof_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.163 | 0.314 | -0.1519 | 0.0029 | no | guard metric 'fails' got worse (28.750 -> 40.000) |
| c2 | bundle | 0.163 | 0.089 | +0.0734 | 0.0064 | yes |  |
| c3 | scale_output | 0.089 | 0.206 | -0.1168 | 0.0034 | no | guard metric 'fails' got worse (10.000 -> 16.625) |
| c4 | fit_output_map | 0.089 | 0.070 | +0.0186 | 0.0029 | yes |  |
| c5 | scale_param | 0.070 | 0.710 | -0.6396 | 0.0044 | no | guard metric 'fails' got worse (5.500 -> 40.000) |
| scale_output:k=4.0 | scale_output | 0.070 | 0.027 | +0.0436 | 0.0021 | yes |  |

## v1_bestof (results/compare_toy/v1_bestof_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.162 | 0.313 | -0.1512 | 0.0033 | no | guard metric 'fails' got worse (29.000 -> 40.000) |
| c2 | bundle | 0.162 | 0.088 | +0.0742 | 0.0077 | yes |  |
| c3 | scale_output | 0.088 | 0.204 | -0.1159 | 0.0023 | no | guard metric 'fails' got worse (10.500 -> 17.000) |
| c4 | fit_output_map | 0.088 | 0.068 | +0.0197 | 0.0025 | yes |  |
| c5 | scale_param | 0.068 | 0.709 | -0.6412 | 0.0036 | no | guard metric 'fails' got worse (5.875 -> 40.000) |
| scale_output:k=4.0 | scale_output | 0.068 | 0.027 | +0.0414 | 0.0022 | yes |  |

## v1_bestof (results/compare_toy/v1_bestof_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.162 | 0.313 | -0.1511 | 0.0034 | no | guard metric 'fails' got worse (27.875 -> 40.000) |
| c2 | bundle | 0.162 | 0.087 | +0.0751 | 0.0042 | yes |  |
| c3 | scale_output | 0.087 | 0.201 | -0.1144 | 0.0034 | no | guard metric 'fails' got worse (7.875 -> 16.875) |
| c4 | fit_output_map | 0.087 | 0.067 | +0.0197 | 0.0018 | yes |  |
| c5 | scale_param | 0.067 | 0.706 | -0.6389 | 0.0043 | no | guard metric 'fails' got worse (4.625 -> 40.000) |
| scale_output:k=4.0 | scale_output | 0.067 | 0.028 | +0.0395 | 0.0026 | yes |  |

## v1_bestof (results/compare_toy/v1_bestof_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.161 | 0.314 | -0.1535 | 0.0055 | no | guard metric 'fails' got worse (27.000 -> 40.000) |
| c2 | bundle | 0.161 | 0.089 | +0.0723 | 0.0038 | yes |  |
| c3 | scale_output | 0.089 | 0.204 | -0.1153 | 0.0036 | no | guard metric 'fails' got worse (9.875 -> 16.750) |
| c4 | fit_output_map | 0.089 | 0.070 | +0.0184 | 0.0022 | yes |  |
| c5 | scale_param | 0.070 | 0.706 | -0.6356 | 0.0052 | no | guard metric 'fails' got worse (5.375 -> 40.000) |
| scale_output:k=4.0 | scale_output | 0.070 | 0.029 | +0.0417 | 0.0017 | yes |  |

## v1 (results/compare_toy/v1_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.163 | 0.313 | -0.1503 | 0.0027 | no | guard metric 'fails' got worse (29.125 -> 40.000) |
| c2 | bundle | 0.163 | 0.088 | +0.0743 | 0.0040 | yes |  |
| c3 | scale_output | 0.088 | 0.202 | -0.1136 | 0.0029 | no | guard metric 'fails' got worse (9.750 -> 15.875) |
| c4 | fit_output_map | 0.088 | 0.070 | +0.0182 | 0.0016 | yes |  |
| c5 | scale_param | 0.070 | 0.706 | -0.6359 | 0.0053 | no | guard metric 'fails' got worse (5.625 -> 40.000) |
| scale_output:k=1.25 | scale_output | 0.070 | 0.055 | +0.0155 | 0.0009 | yes |  |
| scale_output:k=1.5 | scale_output | 0.055 | 0.040 | +0.0153 | 0.0009 | yes |  |
| scale_output:k=2.0 | scale_output | 0.040 | 0.028 | +0.0111 | 0.0008 | yes |  |

## v1 (results/compare_toy/v1_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.160 | 0.315 | -0.1548 | 0.0043 | no | guard metric 'fails' got worse (28.375 -> 40.000) |
| c2 | bundle | 0.160 | 0.087 | +0.0729 | 0.0053 | yes |  |
| c3 | scale_output | 0.087 | 0.203 | -0.1158 | 0.0034 | no | guard metric 'fails' got worse (9.500 -> 16.750) |
| c4 | fit_output_map | 0.087 | 0.067 | +0.0201 | 0.0023 | yes |  |
| c5 | scale_param | 0.067 | 0.709 | -0.6417 | 0.0054 | no | guard metric 'fails' got worse (5.375 -> 40.000) |
| scale_output:k=1.25 | scale_output | 0.067 | 0.051 | +0.0162 | 0.0005 | yes |  |
| scale_output:k=1.5 | scale_output | 0.051 | 0.036 | +0.0147 | 0.0006 | yes |  |
| scale_output:k=2.0 | scale_output | 0.036 | 0.027 | +0.0096 | 0.0012 | yes |  |

## v1 (results/compare_toy/v1_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.164 | 0.315 | -0.1512 | 0.0052 | no | guard metric 'fails' got worse (28.875 -> 40.000) |
| c2 | bundle | 0.164 | 0.090 | +0.0742 | 0.0071 | yes |  |
| c3 | scale_output | 0.090 | 0.206 | -0.1157 | 0.0033 | no | guard metric 'fails' got worse (10.250 -> 17.500) |
| c4 | fit_output_map | 0.090 | 0.071 | +0.0188 | 0.0019 | yes |  |
| c5 | scale_param | 0.071 | 0.709 | -0.6382 | 0.0041 | no | guard metric 'fails' got worse (6.500 -> 40.000) |
| scale_output:k=1.25 | scale_output | 0.071 | 0.055 | +0.0164 | 0.0004 | yes |  |
| scale_output:k=1.5 | scale_output | 0.055 | 0.039 | +0.0159 | 0.0008 | yes |  |
| scale_output:k=2.0 | scale_output | 0.039 | 0.027 | +0.0117 | 0.0018 | yes |  |

## v1 (results/compare_toy/v1_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.161 | 0.314 | -0.1522 | 0.0048 | no | guard metric 'fails' got worse (28.250 -> 40.000) |
| c2 | bundle | 0.161 | 0.087 | +0.0743 | 0.0078 | yes |  |
| c3 | scale_output | 0.087 | 0.203 | -0.1161 | 0.0031 | no | guard metric 'fails' got worse (10.125 -> 17.500) |
| c4 | fit_output_map | 0.087 | 0.068 | +0.0188 | 0.0033 | yes |  |
| c5 | scale_param | 0.068 | 0.707 | -0.6391 | 0.0047 | no | guard metric 'fails' got worse (5.000 -> 40.000) |
| scale_output:k=1.25 | scale_output | 0.068 | 0.052 | +0.0158 | 0.0007 | yes |  |
| scale_output:k=1.5 | scale_output | 0.052 | 0.038 | +0.0148 | 0.0009 | yes |  |
| scale_output:k=2.0 | scale_output | 0.038 | 0.027 | +0.0104 | 0.0016 | yes |  |

## v1 (results/compare_toy/v1_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.164 | 0.313 | -0.1496 | 0.0030 | no | guard metric 'fails' got worse (29.500 -> 40.000) |
| c2 | bundle | 0.164 | 0.091 | +0.0729 | 0.0053 | yes |  |
| c3 | scale_output | 0.091 | 0.207 | -0.1160 | 0.0042 | no | guard metric 'fails' got worse (11.375 -> 17.750) |
| c4 | fit_output_map | 0.091 | 0.072 | +0.0187 | 0.0024 | yes |  |
| c5 | scale_param | 0.072 | 0.706 | -0.6336 | 0.0031 | no | guard metric 'fails' got worse (6.125 -> 40.000) |
| scale_output:k=1.25 | scale_output | 0.072 | 0.055 | +0.0167 | 0.0005 | yes |  |
| scale_output:k=1.5 | scale_output | 0.055 | 0.039 | +0.0161 | 0.0008 | yes |  |
| scale_output:k=2.0 | scale_output | 0.039 | 0.028 | +0.0113 | 0.0011 | yes |  |

## v1 (results/compare_toy/v1_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.161 | 0.317 | -0.1560 | 0.0030 | no | guard metric 'fails' got worse (28.250 -> 40.000) |
| c2 | bundle | 0.161 | 0.085 | +0.0761 | 0.0056 | yes |  |
| c3 | scale_output | 0.085 | 0.201 | -0.1164 | 0.0039 | no | guard metric 'fails' got worse (8.500 -> 15.875) |
| c4 | fit_output_map | 0.085 | 0.067 | +0.0177 | 0.0024 | yes |  |
| c5 | scale_param | 0.067 | 0.709 | -0.6419 | 0.0043 | no | guard metric 'fails' got worse (5.375 -> 40.000) |
| scale_output:k=1.25 | scale_output | 0.067 | 0.052 | +0.0157 | 0.0006 | yes |  |
| scale_output:k=1.5 | scale_output | 0.052 | 0.037 | +0.0150 | 0.0011 | yes |  |
| scale_output:k=2.0 | scale_output | 0.037 | 0.027 | +0.0100 | 0.0014 | yes |  |

## v1 (results/compare_toy/v1_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.163 | 0.314 | -0.1519 | 0.0029 | no | guard metric 'fails' got worse (28.750 -> 40.000) |
| c2 | bundle | 0.163 | 0.089 | +0.0734 | 0.0064 | yes |  |
| c3 | scale_output | 0.089 | 0.206 | -0.1168 | 0.0034 | no | guard metric 'fails' got worse (10.000 -> 16.625) |
| c4 | fit_output_map | 0.089 | 0.070 | +0.0186 | 0.0029 | yes |  |
| c5 | scale_param | 0.070 | 0.710 | -0.6396 | 0.0044 | no | guard metric 'fails' got worse (5.500 -> 40.000) |
| scale_output:k=1.25 | scale_output | 0.070 | 0.054 | +0.0164 | 0.0008 | yes |  |
| scale_output:k=1.5 | scale_output | 0.054 | 0.039 | +0.0154 | 0.0008 | yes |  |
| scale_output:k=2.0 | scale_output | 0.039 | 0.027 | +0.0112 | 0.0009 | yes |  |

## v1 (results/compare_toy/v1_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.162 | 0.313 | -0.1512 | 0.0033 | no | guard metric 'fails' got worse (29.000 -> 40.000) |
| c2 | bundle | 0.162 | 0.088 | +0.0742 | 0.0077 | yes |  |
| c3 | scale_output | 0.088 | 0.204 | -0.1159 | 0.0023 | no | guard metric 'fails' got worse (10.500 -> 17.000) |
| c4 | fit_output_map | 0.088 | 0.068 | +0.0197 | 0.0025 | yes |  |
| c5 | scale_param | 0.068 | 0.709 | -0.6412 | 0.0036 | no | guard metric 'fails' got worse (5.875 -> 40.000) |
| scale_output:k=1.25 | scale_output | 0.068 | 0.053 | +0.0153 | 0.0007 | yes |  |
| scale_output:k=1.5 | scale_output | 0.053 | 0.038 | +0.0146 | 0.0009 | yes |  |
| scale_output:k=2.0 | scale_output | 0.038 | 0.027 | +0.0109 | 0.0014 | yes |  |

## v1 (results/compare_toy/v1_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.162 | 0.313 | -0.1511 | 0.0034 | no | guard metric 'fails' got worse (27.875 -> 40.000) |
| c2 | bundle | 0.162 | 0.087 | +0.0751 | 0.0042 | yes |  |
| c3 | scale_output | 0.087 | 0.201 | -0.1144 | 0.0034 | no | guard metric 'fails' got worse (7.875 -> 16.875) |
| c4 | fit_output_map | 0.087 | 0.067 | +0.0197 | 0.0018 | yes |  |
| c5 | scale_param | 0.067 | 0.706 | -0.6389 | 0.0043 | no | guard metric 'fails' got worse (4.625 -> 40.000) |
| scale_output:k=1.25 | scale_output | 0.067 | 0.052 | +0.0153 | 0.0009 | yes |  |
| scale_output:k=1.5 | scale_output | 0.052 | 0.038 | +0.0140 | 0.0011 | yes |  |
| scale_output:k=2.0 | scale_output | 0.038 | 0.028 | +0.0097 | 0.0010 | yes |  |

## v1 (results/compare_toy/v1_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.161 | 0.314 | -0.1535 | 0.0055 | no | guard metric 'fails' got worse (27.000 -> 40.000) |
| c2 | bundle | 0.161 | 0.089 | +0.0723 | 0.0038 | yes |  |
| c3 | scale_output | 0.089 | 0.204 | -0.1153 | 0.0036 | no | guard metric 'fails' got worse (9.875 -> 16.750) |
| c4 | fit_output_map | 0.089 | 0.070 | +0.0184 | 0.0022 | yes |  |
| c5 | scale_param | 0.070 | 0.706 | -0.6356 | 0.0052 | no | guard metric 'fails' got worse (5.375 -> 40.000) |
| scale_output:k=1.25 | scale_output | 0.070 | 0.054 | +0.0160 | 0.0007 | yes |  |
| scale_output:k=1.5 | scale_output | 0.054 | 0.039 | +0.0151 | 0.0009 | yes |  |
| scale_output:k=2.0 | scale_output | 0.039 | 0.029 | +0.0101 | 0.0008 | yes |  |

## v2 (results/compare_toy/v2_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.163 | 0.088 | +0.0743 | 0.0040 | yes |  |
| fit_residual_units:seed=0 | fit_residual_units | 0.088 | 0.063 | +0.0257 | 0.0023 | yes |  |
| scale_output:k=4.0 | scale_output | 0.063 | 0.027 | +0.0362 | 0.0027 | yes |  |

## v2 (results/compare_toy/v2_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.160 | 0.087 | +0.0729 | 0.0053 | yes |  |
| fit_residual_units:seed=1 | fit_residual_units | 0.087 | 0.056 | +0.0311 | 0.0026 | yes |  |
| scale_output:k=4.0 | scale_output | 0.056 | 0.028 | +0.0279 | 0.0019 | yes |  |

## v2 (results/compare_toy/v2_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.164 | 0.090 | +0.0742 | 0.0071 | yes |  |
| fit_residual_units:seed=2 | fit_residual_units | 0.090 | 0.063 | +0.0272 | 0.0026 | yes |  |
| scale_output:k=4.0 | scale_output | 0.063 | 0.025 | +0.0377 | 0.0023 | yes |  |

## v2 (results/compare_toy/v2_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.161 | 0.087 | +0.0743 | 0.0078 | yes |  |
| fit_residual_units:seed=3 | fit_residual_units | 0.087 | 0.060 | +0.0274 | 0.0035 | yes |  |
| scale_output:k=4.0 | scale_output | 0.060 | 0.026 | +0.0333 | 0.0018 | yes |  |

## v2 (results/compare_toy/v2_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.164 | 0.091 | +0.0729 | 0.0053 | yes |  |
| fit_residual_units:seed=4 | fit_residual_units | 0.091 | 0.065 | +0.0263 | 0.0034 | yes |  |
| scale_output:k=4.0 | scale_output | 0.065 | 0.026 | +0.0381 | 0.0027 | yes |  |

## v2 (results/compare_toy/v2_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.161 | 0.085 | +0.0761 | 0.0056 | yes |  |
| fit_residual_units:seed=5 | fit_residual_units | 0.085 | 0.058 | +0.0273 | 0.0028 | yes |  |
| scale_output:k=4.0 | scale_output | 0.058 | 0.022 | +0.0356 | 0.0021 | yes |  |

## v2 (results/compare_toy/v2_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.163 | 0.089 | +0.0734 | 0.0064 | yes |  |
| fit_residual_units:seed=6 | fit_residual_units | 0.089 | 0.060 | +0.0287 | 0.0036 | yes |  |
| scale_output:k=4.0 | scale_output | 0.060 | 0.024 | +0.0363 | 0.0023 | yes |  |

## v2 (results/compare_toy/v2_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.162 | 0.088 | +0.0742 | 0.0077 | yes |  |
| fit_residual_units:seed=7 | fit_residual_units | 0.088 | 0.059 | +0.0291 | 0.0031 | yes |  |
| scale_output:k=4.0 | scale_output | 0.059 | 0.026 | +0.0323 | 0.0026 | yes |  |

## v2 (results/compare_toy/v2_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.162 | 0.087 | +0.0751 | 0.0042 | yes |  |
| fit_residual_units:seed=8 | fit_residual_units | 0.087 | 0.058 | +0.0291 | 0.0026 | yes |  |
| scale_output:k=4.0 | scale_output | 0.058 | 0.026 | +0.0321 | 0.0014 | yes |  |

## v2 (results/compare_toy/v2_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.161 | 0.089 | +0.0723 | 0.0038 | yes |  |
| fit_residual_units:seed=9 | fit_residual_units | 0.089 | 0.059 | +0.0294 | 0.0030 | yes |  |
| scale_output:k=4.0 | scale_output | 0.059 | 0.026 | +0.0330 | 0.0018 | yes |  |

## v2_search (results/compare_toy/v2_search_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.163 | 0.088 | +0.0743 | 0.0040 | yes |  |
| fit_residual_units:seed=0 | fit_residual_units | 0.088 | 0.063 | +0.0257 | 0.0023 | yes |  |
| scale_output:search | scale_output | 0.063 | 0.022 | +0.0404 | 0.0029 | yes |  |

## v2_search (results/compare_toy/v2_search_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.160 | 0.087 | +0.0729 | 0.0053 | yes |  |
| fit_residual_units:seed=1 | fit_residual_units | 0.087 | 0.056 | +0.0311 | 0.0026 | yes |  |
| scale_output:search | scale_output | 0.056 | 0.025 | +0.0309 | 0.0020 | yes |  |

## v2_search (results/compare_toy/v2_search_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.164 | 0.090 | +0.0742 | 0.0071 | yes |  |
| fit_residual_units:seed=2 | fit_residual_units | 0.090 | 0.063 | +0.0272 | 0.0026 | yes |  |
| scale_output:search | scale_output | 0.063 | 0.021 | +0.0422 | 0.0027 | yes |  |

## v2_search (results/compare_toy/v2_search_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.161 | 0.087 | +0.0743 | 0.0078 | yes |  |
| fit_residual_units:seed=3 | fit_residual_units | 0.087 | 0.060 | +0.0274 | 0.0035 | yes |  |
| scale_output:search | scale_output | 0.060 | 0.023 | +0.0366 | 0.0020 | yes |  |

## v2_search (results/compare_toy/v2_search_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.164 | 0.091 | +0.0729 | 0.0053 | yes |  |
| fit_residual_units:seed=4 | fit_residual_units | 0.091 | 0.065 | +0.0263 | 0.0034 | yes |  |
| scale_output:search | scale_output | 0.065 | 0.022 | +0.0422 | 0.0029 | yes |  |

## v2_search (results/compare_toy/v2_search_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.161 | 0.085 | +0.0761 | 0.0056 | yes |  |
| fit_residual_units:seed=5 | fit_residual_units | 0.085 | 0.058 | +0.0273 | 0.0028 | yes |  |
| scale_output:search | scale_output | 0.058 | 0.018 | +0.0396 | 0.0024 | yes |  |

## v2_search (results/compare_toy/v2_search_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.163 | 0.089 | +0.0734 | 0.0064 | yes |  |
| fit_residual_units:seed=6 | fit_residual_units | 0.089 | 0.060 | +0.0287 | 0.0036 | yes |  |
| scale_output:search | scale_output | 0.060 | 0.020 | +0.0406 | 0.0024 | yes |  |

## v2_search (results/compare_toy/v2_search_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.162 | 0.088 | +0.0742 | 0.0077 | yes |  |
| fit_residual_units:seed=7 | fit_residual_units | 0.088 | 0.059 | +0.0291 | 0.0031 | yes |  |
| scale_output:search | scale_output | 0.059 | 0.023 | +0.0356 | 0.0025 | yes |  |

## v2_search (results/compare_toy/v2_search_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.162 | 0.087 | +0.0751 | 0.0042 | yes |  |
| fit_residual_units:seed=8 | fit_residual_units | 0.087 | 0.058 | +0.0291 | 0.0026 | yes |  |
| scale_output:search | scale_output | 0.058 | 0.023 | +0.0351 | 0.0011 | yes |  |

## v2_search (results/compare_toy/v2_search_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c2 | bundle | 0.161 | 0.089 | +0.0723 | 0.0038 | yes |  |
| fit_residual_units:seed=9 | fit_residual_units | 0.089 | 0.059 | +0.0294 | 0.0030 | yes |  |
| scale_output:search | scale_output | 0.059 | 0.023 | +0.0368 | 0.0018 | yes |  |
