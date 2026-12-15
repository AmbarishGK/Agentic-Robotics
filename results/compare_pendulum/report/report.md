# Results

Mean +- std across runs (each run itself averages its seeds). 'rollout sets used' counts (policy, seed) evaluations paid for while tuning, a measure of cost.

## gym/Pendulum-v1/{'g': 10.0}/seeds+2000000

| run | n runs | return start | return end | weights changed | edits kept | rollout sets used |
|---|---|---|---|---|---|---|
| finetune | 10 | -152.002 +- 5.034 | -152.213 +- 5.078 | 100.00% | 1.0 | 32 |
| fit | 10 | -152.002 +- 5.034 | -158.825 +- 4.796 | 0.00% | 1.5 | 80 |
| random_gate | 10 | -152.002 +- 5.034 | -213.392 +- 180.730 | 3.29% | 8.5 | 320 |
| random_robust_gate | 10 | -152.002 +- 5.034 | -152.618 +- 5.471 | 3.45% | 9.0 | 624 |
| random | 10 | -152.002 +- 5.034 | -213.392 +- 180.730 | 3.29% | 8.5 | 184 |
| v1_robust_gate | 10 | -152.002 +- 5.034 | -152.938 +- 6.178 | 0.00% | 3.8 | 246 |
| v1 | 10 | -152.002 +- 5.034 | -152.938 +- 6.178 | 0.00% | 3.8 | 64 |
| v2_robust_gate | 10 | -152.002 +- 5.034 | -152.939 +- 6.163 | 0.00% | 2.0 | 164 |
| v2 | 10 | -152.002 +- 5.034 | -152.939 +- 6.163 | 0.00% | 2.0 | 100 |
| v2_search | 10 | -152.002 +- 5.034 | -209.734 +- 169.238 | 0.00% | 1.0 | 206 |

![gym/Pendulum-v1/{'g': 10.0}/seeds+2000000](gym_Pendulum_v1___g___10_0__seeds_2000000.png)

## gym/Pendulum-v1/{'g': 13.0}/seeds+2000000

| run | n runs | return start | return end | weights changed | edits kept | rollout sets used |
|---|---|---|---|---|---|---|
| finetune | 10 | -174.293 +- 5.773 | -175.795 +- 6.194 | 100.00% | 1.0 | 32 |
| fit | 10 | -174.293 +- 5.773 | -177.201 +- 6.687 | 0.00% | 1.5 | 80 |
| random_gate | 10 | -174.293 +- 5.773 | -233.148 +- 176.994 | 3.29% | 8.5 | 320 |
| random_robust_gate | 10 | -174.293 +- 5.773 | -174.233 +- 6.070 | 3.45% | 9.0 | 624 |
| random | 10 | -174.293 +- 5.773 | -233.148 +- 176.994 | 3.29% | 8.5 | 184 |
| v1_robust_gate | 10 | -174.293 +- 5.773 | -173.719 +- 5.096 | 0.00% | 3.8 | 246 |
| v1 | 10 | -174.293 +- 5.773 | -173.719 +- 5.096 | 0.00% | 3.8 | 64 |
| v2_robust_gate | 10 | -174.293 +- 5.773 | -173.871 +- 5.169 | 0.00% | 2.0 | 164 |
| v2 | 10 | -174.293 +- 5.773 | -173.871 +- 5.169 | 0.00% | 2.0 | 100 |
| v2_search | 10 | -174.293 +- 5.773 | -174.597 +- 6.326 | 0.00% | 1.0 | 206 |

![gym/Pendulum-v1/{'g': 13.0}/seeds+2000000](gym_Pendulum_v1___g___13_0__seeds_2000000.png)

## gym/Pendulum-v1/{'g': 14.0}/seeds+2000000

| run | n runs | return start | return end | weights changed | edits kept | rollout sets used |
|---|---|---|---|---|---|---|
| finetune | 10 | -963.639 +- 18.842 | -184.423 +- 6.797 | 100.00% | 1.0 | 32 |
| fit | 10 | -963.639 +- 18.842 | -192.103 +- 9.825 | 0.00% | 1.5 | 80 |
| random_gate | 10 | -963.639 +- 18.842 | -747.212 +- 220.484 | 3.29% | 8.5 | 320 |
| random_robust_gate | 10 | -963.639 +- 18.842 | -779.038 +- 221.431 | 3.45% | 9.0 | 624 |
| random | 10 | -963.639 +- 18.842 | -747.212 +- 220.484 | 3.29% | 8.5 | 184 |
| v1_robust_gate | 10 | -963.639 +- 18.842 | -183.945 +- 8.374 | 0.00% | 3.8 | 246 |
| v1 | 10 | -963.639 +- 18.842 | -183.945 +- 8.374 | 0.00% | 3.8 | 64 |
| v2_robust_gate | 10 | -963.639 +- 18.842 | -183.931 +- 8.375 | 0.00% | 2.0 | 164 |
| v2 | 10 | -963.639 +- 18.842 | -183.931 +- 8.375 | 0.00% | 2.0 | 100 |
| v2_search | 10 | -963.639 +- 18.842 | -183.166 +- 7.113 | 0.00% | 1.0 | 206 |

![gym/Pendulum-v1/{'g': 14.0}/seeds+2000000](gym_Pendulum_v1___g___14_0__seeds_2000000.png)

# Every claim, per run

## finetune (results/compare_pendulum/finetune_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=0 | finetune_teacher | -1037.202 | -187.424 | +849.7772 | 60.9343 | yes |  |

## finetune (results/compare_pendulum/finetune_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=1 | finetune_teacher | -934.726 | -169.121 | +765.6041 | 78.4763 | yes |  |

## finetune (results/compare_pendulum/finetune_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=2 | finetune_teacher | -935.193 | -188.966 | +746.2268 | 87.6912 | yes |  |

## finetune (results/compare_pendulum/finetune_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=3 | finetune_teacher | -931.121 | -164.083 | +767.0381 | 74.5577 | yes |  |

## finetune (results/compare_pendulum/finetune_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=4 | finetune_teacher | -956.298 | -183.965 | +772.3332 | 68.9218 | yes |  |

## finetune (results/compare_pendulum/finetune_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=5 | finetune_teacher | -1009.109 | -164.134 | +844.9752 | 59.6900 | yes |  |

## finetune (results/compare_pendulum/finetune_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=6 | finetune_teacher | -1016.682 | -203.919 | +812.7628 | 78.2766 | yes |  |

## finetune (results/compare_pendulum/finetune_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=7 | finetune_teacher | -959.194 | -188.359 | +770.8353 | 98.5769 | yes |  |

## finetune (results/compare_pendulum/finetune_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=8 | finetune_teacher | -1013.101 | -197.869 | +815.2322 | 61.2488 | yes |  |

## finetune (results/compare_pendulum/finetune_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=9 | finetune_teacher | -955.000 | -177.096 | +777.9040 | 72.0159 | yes |  |

## fit (results/compare_pendulum/fit_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=0 | fit_residual_units | -1037.202 | -204.130 | +833.0712 | 59.3598 | yes |  |
| scale_output:k=1.5 | scale_output | -204.130 | -198.865 | +5.2656 | 8.2089 | no | gain not larger than noise |

## fit (results/compare_pendulum/fit_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=1 | fit_residual_units | -934.726 | -182.023 | +752.7029 | 69.5425 | yes |  |
| scale_output:k=1.5 | scale_output | -182.023 | -167.175 | +14.8481 | 16.2619 | no | gain not larger than noise |

## fit (results/compare_pendulum/fit_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=2 | fit_residual_units | -935.193 | -214.652 | +720.5411 | 86.8354 | yes |  |
| scale_output:k=1.5 | scale_output | -214.652 | -193.689 | +20.9634 | 17.3267 | yes |  |

## fit (results/compare_pendulum/fit_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=3 | fit_residual_units | -931.121 | -187.109 | +744.0126 | 70.5344 | yes |  |
| scale_output:k=2.0 | scale_output | -187.109 | -162.821 | +24.2884 | 9.2983 | yes |  |

## fit (results/compare_pendulum/fit_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=4 | fit_residual_units | -956.298 | -202.037 | +754.2618 | 70.6770 | yes |  |
| scale_output:k=1.5 | scale_output | -202.037 | -190.252 | +11.7844 | 13.1947 | no | gain not larger than noise |

## fit (results/compare_pendulum/fit_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=5 | fit_residual_units | -1009.109 | -263.626 | +745.4824 | 60.5962 | yes |  |
| scale_output:k=1.5 | scale_output | -263.626 | -172.958 | +90.6686 | 28.4406 | yes |  |

## fit (results/compare_pendulum/fit_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=6 | fit_residual_units | -1016.682 | -220.662 | +796.0204 | 72.4584 | yes |  |
| scale_output:k=1.5 | scale_output | -220.662 | -205.427 | +15.2347 | 13.0006 | yes |  |

## fit (results/compare_pendulum/fit_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=7 | fit_residual_units | -959.194 | -207.567 | +751.6269 | 94.0481 | yes |  |
| scale_output:k=1.2 | scale_output | -207.567 | -196.351 | +11.2164 | 9.3101 | yes |  |

## fit (results/compare_pendulum/fit_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=8 | fit_residual_units | -1013.101 | -205.569 | +807.5325 | 62.5397 | yes |  |
| scale_output:k=1.5 | scale_output | -205.569 | -196.972 | +8.5967 | 9.0994 | no | gain not larger than noise |

## fit (results/compare_pendulum/fit_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=9 | fit_residual_units | -955.000 | -180.630 | +774.3696 | 71.1167 | yes |  |
| scale_output:k=1.5 | scale_output | -180.630 | -175.344 | +5.2858 | 8.3972 | no | gain not larger than noise |

## random_gate (results/compare_pendulum/random_gate_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1037.202 | -1140.013 | -102.8117 | 49.4620 | no | got worse |
| rand1 | scale_param | -1037.202 | -1036.071 | +1.1307 | 0.3461 | yes |  |
| rand2 | scale_param | -1036.071 | -1039.017 | -2.9458 | 0.6375 | no | got worse |
| rand3 | scale_param | -1036.071 | -1006.537 | +29.5339 | 6.7701 | yes |  |
| rand4 | scale_param | -1006.537 | -994.817 | +11.7204 | 3.9210 | yes |  |
| rand5 | scale_param | -994.817 | -995.117 | -0.3009 | 0.1215 | no | got worse |
| rand6 | scale_param | -994.817 | -1010.160 | -15.3433 | 4.5093 | no | got worse |
| rand7 | scale_param | -994.817 | -994.840 | -0.0235 | 0.0156 | no | got worse |
| rand8 | scale_param | -994.817 | -994.555 | +0.2619 | 0.1000 | yes |  |
| rand9 | scale_param | -994.555 | -994.758 | -0.2036 | 0.0776 | no | got worse |
| rand10 | scale_param | -994.555 | -994.322 | +0.2332 | 0.0989 | yes |  |
| rand11 | scale_param | -994.322 | -994.314 | +0.0080 | 0.0037 | yes |  |
| rand12 | scale_param | -994.314 | -994.348 | -0.0346 | 0.0288 | no | got worse |
| rand13 | scale_param | -994.314 | -993.345 | +0.9681 | 0.2965 | yes |  |
| rand14 | scale_param | -993.345 | -993.584 | -0.2384 | 0.0635 | no | got worse |
| rand15 | scale_param | -993.345 | -993.277 | +0.0687 | 0.0223 | yes |  |
| rand16 | scale_param | -993.277 | -993.350 | -0.0730 | 0.0227 | no | got worse |
| rand17 | scale_param | -993.277 | -1027.270 | -33.9927 | 9.9083 | no | got worse |
| rand18 | scale_param | -993.277 | -993.098 | +0.1790 | 0.0544 | yes |  |
| rand19 | scale_param | -993.098 | -993.140 | -0.0420 | 0.0142 | no | got worse |

## random_gate (results/compare_pendulum/random_gate_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -934.726 | -934.271 | +0.4546 | 0.1147 | yes |  |
| rand1 | scale_param | -934.271 | -635.669 | +298.6023 | 67.0830 | yes |  |
| rand2 | scale_param | -635.669 | -648.951 | -13.2820 | 5.8234 | no | got worse |
| rand3 | scale_param | -635.669 | -622.982 | +12.6869 | 3.2623 | yes |  |
| rand4 | scale_param | -622.982 | -615.165 | +7.8166 | 7.4200 | yes |  |
| rand5 | scale_param | -615.165 | -642.253 | -27.0875 | 16.8167 | no | got worse |
| rand6 | scale_param | -615.165 | -618.106 | -2.9410 | 6.6315 | no | got worse |
| rand7 | scale_param | -615.165 | -621.275 | -6.1097 | 7.1637 | no | got worse |
| rand8 | scale_param | -615.165 | -865.235 | -250.0698 | 14.3661 | no | got worse |
| rand9 | scale_param | -615.165 | -614.693 | +0.4724 | 0.5706 | no | gain not larger than noise |
| rand10 | scale_param | -615.165 | -614.208 | +0.9573 | 0.4693 | yes |  |
| rand11 | scale_param | -614.208 | -609.019 | +5.1883 | 2.3991 | yes |  |
| rand12 | scale_param | -609.019 | -610.105 | -1.0854 | 1.0503 | no | got worse |
| rand13 | scale_param | -609.019 | -608.978 | +0.0411 | 0.3046 | no | gain not larger than noise |
| rand14 | scale_param | -609.019 | -1124.736 | -515.7166 | 18.8160 | no | got worse |
| rand15 | scale_param | -609.019 | -611.950 | -2.9303 | 1.0214 | no | got worse |
| rand16 | scale_param | -609.019 | -611.341 | -2.3220 | 1.2903 | no | got worse |
| rand17 | scale_param | -609.019 | -608.358 | +0.6615 | 0.5983 | yes |  |
| rand18 | scale_param | -608.358 | -607.490 | +0.8677 | 0.7012 | yes |  |
| rand19 | scale_param | -607.490 | -623.854 | -16.3640 | 7.4931 | no | got worse |

## random_gate (results/compare_pendulum/random_gate_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -935.193 | -993.506 | -58.3128 | 11.0748 | no | got worse |
| rand1 | scale_param | -935.193 | -938.476 | -3.2828 | 1.6499 | no | got worse |
| rand2 | scale_param | -935.193 | -935.606 | -0.4127 | 0.1644 | no | got worse |
| rand3 | scale_param | -935.193 | -934.854 | +0.3391 | 0.1013 | yes |  |
| rand4 | scale_param | -934.854 | -1003.212 | -68.3579 | 9.4129 | no | got worse |
| rand5 | scale_param | -934.854 | -931.514 | +3.3400 | 1.1213 | yes |  |
| rand6 | scale_param | -931.514 | -930.123 | +1.3907 | 0.7376 | yes |  |
| rand7 | scale_param | -930.123 | -929.891 | +0.2320 | 0.1090 | yes |  |
| rand8 | scale_param | -929.891 | -929.890 | +0.0013 | 0.0013 | no | gain not larger than noise |
| rand9 | scale_param | -929.891 | -894.979 | +34.9123 | 13.3070 | yes |  |
| rand10 | scale_param | -894.979 | -894.646 | +0.3331 | 0.1625 | yes |  |
| rand11 | scale_param | -894.646 | -894.655 | -0.0093 | 0.0033 | no | got worse |
| rand12 | scale_param | -894.646 | -894.797 | -0.1515 | 0.0445 | no | got worse |
| rand13 | scale_param | -894.646 | -937.265 | -42.6188 | 16.4551 | no | got worse |
| rand14 | scale_param | -894.646 | -899.328 | -4.6817 | 0.8839 | no | got worse |
| rand15 | scale_param | -894.646 | -868.597 | +26.0485 | 9.6801 | yes |  |
| rand16 | scale_param | -868.597 | -868.390 | +0.2070 | 0.2488 | no | gain not larger than noise |
| rand17 | scale_param | -868.597 | -870.544 | -1.9470 | 1.4235 | no | got worse |
| rand18 | scale_param | -868.597 | -847.810 | +20.7877 | 5.4160 | yes |  |
| rand19 | scale_param | -847.810 | -847.676 | +0.1342 | 0.0724 | yes |  |

## random_gate (results/compare_pendulum/random_gate_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -931.121 | -930.795 | +0.3260 | 0.0792 | yes |  |
| rand1 | scale_param | -930.795 | -924.249 | +6.5463 | 45.3506 | no | gain not larger than noise |
| rand2 | scale_param | -930.795 | -931.167 | -0.3713 | 0.2164 | no | got worse |
| rand3 | scale_param | -930.795 | -930.880 | -0.0845 | 0.0224 | no | got worse |
| rand4 | scale_param | -930.795 | -928.588 | +2.2070 | 0.7633 | yes |  |
| rand5 | scale_param | -928.588 | -928.536 | +0.0528 | 0.0176 | yes |  |
| rand6 | scale_param | -928.536 | -928.976 | -0.4402 | 0.1546 | no | got worse |
| rand7 | scale_param | -928.536 | -928.102 | +0.4337 | 0.1542 | yes |  |
| rand8 | scale_param | -928.102 | -1038.212 | -110.1104 | 61.5667 | no | got worse |
| rand9 | scale_param | -928.102 | -924.792 | +3.3098 | 0.9436 | yes |  |
| rand10 | scale_param | -924.792 | -1169.766 | -244.9738 | 62.8917 | no | got worse |
| rand11 | scale_param | -924.792 | -925.377 | -0.5853 | 0.1918 | no | got worse |
| rand12 | scale_param | -924.792 | -908.632 | +16.1605 | 3.5264 | yes |  |
| rand13 | scale_param | -908.632 | -884.716 | +23.9158 | 6.1540 | yes |  |
| rand14 | scale_param | -884.716 | -884.091 | +0.6252 | 0.2390 | yes |  |
| rand15 | scale_param | -884.091 | -884.175 | -0.0843 | 0.0285 | no | got worse |
| rand16 | scale_param | -884.091 | -880.821 | +3.2701 | 0.7985 | yes |  |
| rand17 | scale_param | -880.821 | -879.015 | +1.8055 | 0.5944 | yes |  |
| rand18 | scale_param | -879.015 | -860.059 | +18.9566 | 6.6060 | yes |  |
| rand19 | scale_param | -860.059 | -852.165 | +7.8938 | 3.5667 | yes |  |

## random_gate (results/compare_pendulum/random_gate_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -956.298 | -956.313 | -0.0146 | 0.0030 | no | got worse |
| rand1 | scale_param | -956.298 | -892.247 | +64.0514 | 4.8334 | yes |  |
| rand2 | scale_param | -892.247 | -882.273 | +9.9744 | 4.4029 | yes |  |
| rand3 | scale_param | -882.273 | -882.279 | -0.0070 | 0.0074 | no | got worse |
| rand4 | scale_param | -882.273 | -881.967 | +0.3051 | 0.1357 | yes |  |
| rand5 | scale_param | -881.967 | -881.989 | -0.0216 | 0.0118 | no | got worse |
| rand6 | scale_param | -881.967 | -818.699 | +63.2682 | 11.4614 | yes |  |
| rand7 | scale_param | -818.699 | -818.109 | +0.5903 | 1.8904 | no | gain not larger than noise |
| rand8 | scale_param | -818.699 | -802.466 | +16.2335 | 7.2712 | yes |  |
| rand9 | scale_param | -802.466 | -686.939 | +115.5265 | 62.5361 | yes |  |
| rand10 | scale_param | -686.939 | -706.508 | -19.5686 | 83.9816 | no | got worse |
| rand11 | scale_param | -686.939 | -657.306 | +29.6333 | 99.4892 | no | gain not larger than noise |
| rand12 | scale_param | -686.939 | -681.316 | +5.6229 | 105.1864 | no | gain not larger than noise |
| rand13 | scale_param | -686.939 | -233.276 | +453.6633 | 51.2677 | yes |  |
| rand14 | scale_param | -233.276 | -233.276 | +0.0004 | 0.0037 | no | gain not larger than noise |
| rand15 | scale_param | -233.276 | -245.668 | -12.3917 | 16.5057 | no | got worse |
| rand16 | scale_param | -233.276 | -233.228 | +0.0483 | 0.0323 | yes |  |
| rand17 | scale_param | -233.228 | -233.196 | +0.0314 | 0.0761 | no | gain not larger than noise |
| rand18 | scale_param | -233.228 | -233.243 | -0.0153 | 0.1010 | no | got worse |
| rand19 | scale_param | -233.228 | -233.264 | -0.0359 | 0.0205 | no | got worse |

## random_gate (results/compare_pendulum/random_gate_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1009.109 | -1009.596 | -0.4872 | 0.1142 | no | got worse |
| rand1 | scale_param | -1009.109 | -1009.133 | -0.0242 | 0.0061 | no | got worse |
| rand2 | scale_param | -1009.109 | -1013.513 | -4.4043 | 1.2419 | no | got worse |
| rand3 | scale_param | -1009.109 | -1008.880 | +0.2286 | 0.0900 | yes |  |
| rand4 | scale_param | -1008.880 | -1010.449 | -1.5690 | 0.6975 | no | got worse |
| rand5 | scale_param | -1008.880 | -1008.929 | -0.0483 | 0.0134 | no | got worse |
| rand6 | scale_param | -1008.880 | -1008.773 | +0.1074 | 0.0311 | yes |  |
| rand7 | scale_param | -1008.773 | -1008.220 | +0.5525 | 0.1412 | yes |  |
| rand8 | scale_param | -1008.220 | -940.718 | +67.5024 | 7.7601 | yes |  |
| rand9 | scale_param | -940.718 | -940.723 | -0.0056 | 0.0028 | no | got worse |
| rand10 | scale_param | -940.718 | -940.747 | -0.0294 | 0.0322 | no | got worse |
| rand11 | scale_param | -940.718 | -999.435 | -58.7175 | 8.7808 | no | got worse |
| rand12 | scale_param | -940.718 | -940.864 | -0.1456 | 0.0939 | no | got worse |
| rand13 | scale_param | -940.718 | -940.927 | -0.2087 | 0.0961 | no | got worse |
| rand14 | scale_param | -940.718 | -1013.937 | -73.2196 | 7.0369 | no | got worse |
| rand15 | scale_param | -940.718 | -942.917 | -2.1991 | 1.2119 | no | got worse |
| rand16 | scale_param | -940.718 | -945.248 | -4.5305 | 2.5015 | no | got worse |
| rand17 | scale_param | -940.718 | -940.721 | -0.0030 | 0.0014 | no | got worse |
| rand18 | scale_param | -940.718 | -940.726 | -0.0082 | 0.0072 | no | got worse |
| rand19 | scale_param | -940.718 | -933.595 | +7.1233 | 5.2372 | yes |  |

## random_gate (results/compare_pendulum/random_gate_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1016.682 | -1016.675 | +0.0073 | 0.0096 | no | gain not larger than noise |
| rand1 | scale_param | -1016.682 | -1045.514 | -28.8318 | 6.5929 | no | got worse |
| rand2 | scale_param | -1016.682 | -1016.679 | +0.0035 | 0.0027 | yes |  |
| rand3 | scale_param | -1016.679 | -1016.440 | +0.2385 | 0.1138 | yes |  |
| rand4 | scale_param | -1016.440 | -1018.910 | -2.4695 | 0.8936 | no | got worse |
| rand5 | scale_param | -1016.440 | -1016.197 | +0.2437 | 0.0919 | yes |  |
| rand6 | scale_param | -1016.197 | -1186.887 | -170.6907 | 47.8950 | no | got worse |
| rand7 | scale_param | -1016.197 | -957.186 | +59.0102 | 9.8434 | yes |  |
| rand8 | scale_param | -957.186 | -929.153 | +28.0331 | 8.0003 | yes |  |
| rand9 | scale_param | -929.153 | -934.348 | -5.1948 | 1.7721 | no | got worse |
| rand10 | scale_param | -929.153 | -929.140 | +0.0134 | 0.0544 | no | gain not larger than noise |
| rand11 | scale_param | -929.153 | -929.181 | -0.0280 | 0.0504 | no | got worse |
| rand12 | scale_param | -929.153 | -929.154 | -0.0006 | 0.0020 | no | got worse |
| rand13 | scale_param | -929.153 | -929.290 | -0.1370 | 0.0515 | no | got worse |
| rand14 | scale_param | -929.153 | -928.923 | +0.2301 | 0.2341 | no | gain not larger than noise |
| rand15 | scale_param | -929.153 | -993.373 | -64.2199 | 9.5074 | no | got worse |
| rand16 | scale_param | -929.153 | -915.111 | +14.0420 | 5.6394 | yes |  |
| rand17 | scale_param | -915.111 | -915.107 | +0.0047 | 0.0149 | no | gain not larger than noise |
| rand18 | scale_param | -915.111 | -911.218 | +3.8930 | 2.0246 | yes |  |
| rand19 | scale_param | -911.218 | -910.280 | +0.9384 | 0.9744 | no | gain not larger than noise |

## random_gate (results/compare_pendulum/random_gate_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -959.194 | -892.558 | +66.6357 | 10.8446 | yes |  |
| rand1 | scale_param | -892.558 | -889.352 | +3.2063 | 1.7945 | yes |  |
| rand2 | scale_param | -889.352 | -881.062 | +8.2902 | 4.5691 | yes |  |
| rand3 | scale_param | -881.062 | -1140.138 | -259.0765 | 83.6673 | no | got worse |
| rand4 | scale_param | -881.062 | -881.052 | +0.0095 | 0.0062 | yes |  |
| rand5 | scale_param | -881.052 | -883.709 | -2.6569 | 1.6364 | no | got worse |
| rand6 | scale_param | -881.052 | -881.057 | -0.0045 | 0.0049 | no | got worse |
| rand7 | scale_param | -881.052 | -880.656 | +0.3966 | 0.1214 | yes |  |
| rand8 | scale_param | -880.656 | -880.613 | +0.0423 | 0.0250 | yes |  |
| rand9 | scale_param | -880.613 | -813.496 | +67.1171 | 10.6989 | yes |  |
| rand10 | scale_param | -813.496 | -813.699 | -0.2024 | 0.9973 | no | got worse |
| rand11 | scale_param | -813.496 | -813.895 | -0.3993 | 0.9598 | no | got worse |
| rand12 | scale_param | -813.496 | -813.735 | -0.2384 | 0.6976 | no | got worse |
| rand13 | scale_param | -813.496 | -896.793 | -83.2968 | 8.6292 | no | got worse |
| rand14 | scale_param | -813.496 | -813.074 | +0.4220 | 0.8429 | no | gain not larger than noise |
| rand15 | scale_param | -813.496 | -777.750 | +35.7462 | 11.1369 | yes |  |
| rand16 | scale_param | -777.750 | -778.194 | -0.4437 | 1.1553 | no | got worse |
| rand17 | scale_param | -777.750 | -783.688 | -5.9378 | 2.5409 | no | got worse |
| rand18 | scale_param | -777.750 | -601.145 | +176.6045 | 47.9681 | yes |  |
| rand19 | scale_param | -601.145 | -797.975 | -196.8295 | 49.7188 | no | got worse |

## random_gate (results/compare_pendulum/random_gate_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1013.101 | -1013.580 | -0.4790 | 0.1602 | no | got worse |
| rand1 | scale_param | -1013.101 | -1017.332 | -4.2302 | 0.9513 | no | got worse |
| rand2 | scale_param | -1013.101 | -1013.446 | -0.3449 | 0.1271 | no | got worse |
| rand3 | scale_param | -1013.101 | -1013.222 | -0.1203 | 0.0529 | no | got worse |
| rand4 | scale_param | -1013.101 | -1013.488 | -0.3867 | 0.2482 | no | got worse |
| rand5 | scale_param | -1013.101 | -1011.544 | +1.5573 | 0.3909 | yes |  |
| rand6 | scale_param | -1011.544 | -1141.904 | -130.3601 | 49.9897 | no | got worse |
| rand7 | scale_param | -1011.544 | -1008.331 | +3.2130 | 0.5814 | yes |  |
| rand8 | scale_param | -1008.331 | -1008.277 | +0.0545 | 0.0124 | yes |  |
| rand9 | scale_param | -1008.277 | -1004.196 | +4.0808 | 0.8061 | yes |  |
| rand10 | scale_param | -1004.196 | -1004.197 | -0.0009 | 0.0003 | no | got worse |
| rand11 | scale_param | -1004.196 | -1003.945 | +0.2511 | 0.0634 | yes |  |
| rand12 | scale_param | -1003.945 | -1003.816 | +0.1290 | 0.0402 | yes |  |
| rand13 | scale_param | -1003.816 | -1003.805 | +0.0108 | 0.0040 | yes |  |
| rand14 | scale_param | -1003.805 | -1003.822 | -0.0174 | 0.0157 | no | got worse |
| rand15 | scale_param | -1003.805 | -1003.796 | +0.0087 | 0.0037 | yes |  |
| rand16 | scale_param | -1003.796 | -1003.987 | -0.1910 | 0.0526 | no | got worse |
| rand17 | scale_param | -1003.796 | -1001.706 | +2.0905 | 0.4152 | yes |  |
| rand18 | scale_param | -1001.706 | -1016.735 | -15.0296 | 2.3693 | no | got worse |
| rand19 | scale_param | -1001.706 | -1001.691 | +0.0143 | 0.0037 | yes |  |

## random_gate (results/compare_pendulum/random_gate_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -955.000 | -956.415 | -1.4148 | 0.4020 | no | got worse |
| rand1 | scale_param | -955.000 | -948.306 | +6.6939 | 2.6085 | yes |  |
| rand2 | scale_param | -948.306 | -949.016 | -0.7103 | 0.2594 | no | got worse |
| rand3 | scale_param | -948.306 | -889.831 | +58.4747 | 11.1893 | yes |  |
| rand4 | scale_param | -889.831 | -1059.668 | -169.8373 | 56.9684 | no | got worse |
| rand5 | scale_param | -889.831 | -889.828 | +0.0031 | 0.0027 | yes |  |
| rand6 | scale_param | -889.828 | -889.830 | -0.0022 | 0.0077 | no | got worse |
| rand7 | scale_param | -889.828 | -888.527 | +1.3006 | 0.6214 | yes |  |
| rand8 | scale_param | -888.527 | -833.018 | +55.5093 | 16.1623 | yes |  |
| rand9 | scale_param | -833.018 | -794.019 | +38.9996 | 10.3152 | yes |  |
| rand10 | scale_param | -794.019 | -794.588 | -0.5692 | 1.0130 | no | got worse |
| rand11 | scale_param | -794.019 | -793.985 | +0.0335 | 0.8997 | no | gain not larger than noise |
| rand12 | scale_param | -794.019 | -797.279 | -3.2608 | 2.6430 | no | got worse |
| rand13 | scale_param | -794.019 | -794.724 | -0.7049 | 2.0385 | no | got worse |
| rand14 | scale_param | -794.019 | -719.609 | +74.4091 | 21.5182 | yes |  |
| rand15 | scale_param | -719.609 | -552.251 | +167.3585 | 36.1192 | yes |  |
| rand16 | scale_param | -552.251 | -549.733 | +2.5177 | 69.0537 | no | gain not larger than noise |
| rand17 | scale_param | -552.251 | -576.658 | -24.4071 | 124.0856 | no | got worse |
| rand18 | scale_param | -552.251 | -569.242 | -16.9910 | 87.6972 | no | got worse |
| rand19 | scale_param | -552.251 | -876.568 | -324.3172 | 38.9768 | no | got worse |

## random_robust_gate (results/compare_pendulum/random_robust_gate_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1037.202 | -1140.013 | -102.8117 | 49.4620 | no | got worse |
| rand1 | scale_param | -1037.202 | -1036.071 | +1.1307 | 0.3461 | yes |  |
| rand2 | scale_param | -1036.071 | -1039.017 | -2.9458 | 0.6375 | no | got worse |
| rand3 | scale_param | -1036.071 | -1006.537 | +29.5339 | 6.7701 | yes |  |
| rand4 | scale_param | -1006.537 | -994.817 | +11.7204 | 3.9210 | yes |  |
| rand5 | scale_param | -994.817 | -995.117 | -0.3009 | 0.1215 | no | got worse |
| rand6 | scale_param | -994.817 | -1010.160 | -15.3433 | 4.5093 | no | got worse |
| rand7 | scale_param | -994.817 | -994.840 | -0.0235 | 0.0156 | no | got worse |
| rand8 | scale_param | -994.817 | -994.555 | +0.2619 | 0.1000 | yes |  |
| rand9 | scale_param | -994.555 | -994.758 | -0.2036 | 0.0776 | no | got worse |
| rand10 | scale_param | -994.555 | -994.322 | +0.2332 | 0.0989 | yes |  |
| rand11 | scale_param | -994.322 | -994.314 | +0.0080 | 0.0037 | yes |  |
| rand12 | scale_param | -994.314 | -994.348 | -0.0346 | 0.0288 | no | got worse |
| rand13 | scale_param | -994.314 | -993.345 | +0.9681 | 0.2965 | yes |  |
| rand14 | scale_param | -993.345 | -993.584 | -0.2384 | 0.0635 | no | got worse |
| rand15 | scale_param | -993.345 | -993.277 | +0.0687 | 0.0223 | yes |  |
| rand16 | scale_param | -993.277 | -993.350 | -0.0730 | 0.0227 | no | got worse |
| rand17 | scale_param | -993.277 | -1027.270 | -33.9927 | 9.9083 | no | got worse |
| rand18 | scale_param | -993.277 | -993.098 | +0.1790 | 0.0544 | yes |  |
| rand19 | scale_param | -993.098 | -993.140 | -0.0420 | 0.0142 | no | got worse |

## random_robust_gate (results/compare_pendulum/random_robust_gate_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -934.726 | -934.271 | +0.4546 | 0.1147 | yes |  |
| rand1 | scale_param | -934.271 | -635.669 | +298.6023 | 67.0830 | no | held-out gate gym/Pendulum-v1/{'g': 12.0}/seeds+3000000 got worse (-143.610 -> -765.331) |
| rand2 | scale_param | -934.271 | -933.483 | +0.7884 | 0.3029 | yes |  |
| rand3 | scale_param | -933.483 | -934.560 | -1.0772 | 0.3890 | no | got worse |
| rand4 | scale_param | -933.483 | -937.976 | -4.4937 | 0.9629 | no | got worse |
| rand5 | scale_param | -933.483 | -923.555 | +9.9271 | 2.7335 | yes |  |
| rand6 | scale_param | -923.555 | -923.352 | +0.2039 | 0.0733 | yes |  |
| rand7 | scale_param | -923.352 | -922.844 | +0.5072 | 0.1647 | yes |  |
| rand8 | scale_param | -922.844 | -929.980 | -7.1358 | 2.0593 | no | got worse |
| rand9 | scale_param | -922.844 | -922.536 | +0.3089 | 0.0982 | yes |  |
| rand10 | scale_param | -922.536 | -921.512 | +1.0232 | 0.2929 | yes |  |
| rand11 | scale_param | -921.512 | -922.413 | -0.9005 | 0.2487 | no | got worse |
| rand12 | scale_param | -921.512 | -921.204 | +0.3087 | 0.1083 | yes |  |
| rand13 | scale_param | -921.204 | -921.230 | -0.0268 | 0.0092 | no | got worse |
| rand14 | scale_param | -921.204 | -1102.971 | -181.7675 | 52.5186 | no | got worse |
| rand15 | scale_param | -921.204 | -921.164 | +0.0398 | 0.0397 | yes |  |
| rand16 | scale_param | -921.164 | -919.789 | +1.3746 | 0.4215 | yes |  |
| rand17 | scale_param | -919.789 | -921.938 | -2.1490 | 0.6193 | no | got worse |
| rand18 | scale_param | -919.789 | -920.845 | -1.0558 | 0.3366 | no | got worse |
| rand19 | scale_param | -919.789 | -916.718 | +3.0715 | 0.7916 | yes |  |

## random_robust_gate (results/compare_pendulum/random_robust_gate_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -935.193 | -993.506 | -58.3128 | 11.0748 | no | got worse |
| rand1 | scale_param | -935.193 | -938.476 | -3.2828 | 1.6499 | no | got worse |
| rand2 | scale_param | -935.193 | -935.606 | -0.4127 | 0.1644 | no | got worse |
| rand3 | scale_param | -935.193 | -934.854 | +0.3391 | 0.1013 | yes |  |
| rand4 | scale_param | -934.854 | -1003.212 | -68.3579 | 9.4129 | no | got worse |
| rand5 | scale_param | -934.854 | -931.514 | +3.3400 | 1.1213 | yes |  |
| rand6 | scale_param | -931.514 | -930.123 | +1.3907 | 0.7376 | yes |  |
| rand7 | scale_param | -930.123 | -929.891 | +0.2320 | 0.1090 | yes |  |
| rand8 | scale_param | -929.891 | -929.890 | +0.0013 | 0.0013 | no | gain not larger than noise |
| rand9 | scale_param | -929.891 | -894.979 | +34.9123 | 13.3070 | yes |  |
| rand10 | scale_param | -894.979 | -894.646 | +0.3331 | 0.1625 | yes |  |
| rand11 | scale_param | -894.646 | -894.655 | -0.0093 | 0.0033 | no | got worse |
| rand12 | scale_param | -894.646 | -894.797 | -0.1515 | 0.0445 | no | got worse |
| rand13 | scale_param | -894.646 | -937.265 | -42.6188 | 16.4551 | no | got worse |
| rand14 | scale_param | -894.646 | -899.328 | -4.6817 | 0.8839 | no | got worse |
| rand15 | scale_param | -894.646 | -868.597 | +26.0485 | 9.6801 | yes |  |
| rand16 | scale_param | -868.597 | -868.390 | +0.2070 | 0.2488 | no | gain not larger than noise |
| rand17 | scale_param | -868.597 | -870.544 | -1.9470 | 1.4235 | no | got worse |
| rand18 | scale_param | -868.597 | -847.810 | +20.7877 | 5.4160 | yes |  |
| rand19 | scale_param | -847.810 | -847.676 | +0.1342 | 0.0724 | yes |  |

## random_robust_gate (results/compare_pendulum/random_robust_gate_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -931.121 | -930.795 | +0.3260 | 0.0792 | yes |  |
| rand1 | scale_param | -930.795 | -924.249 | +6.5463 | 45.3506 | no | gain not larger than noise |
| rand2 | scale_param | -930.795 | -931.167 | -0.3713 | 0.2164 | no | got worse |
| rand3 | scale_param | -930.795 | -930.880 | -0.0845 | 0.0224 | no | got worse |
| rand4 | scale_param | -930.795 | -928.588 | +2.2070 | 0.7633 | yes |  |
| rand5 | scale_param | -928.588 | -928.536 | +0.0528 | 0.0176 | yes |  |
| rand6 | scale_param | -928.536 | -928.976 | -0.4402 | 0.1546 | no | got worse |
| rand7 | scale_param | -928.536 | -928.102 | +0.4337 | 0.1542 | yes |  |
| rand8 | scale_param | -928.102 | -1038.212 | -110.1104 | 61.5667 | no | got worse |
| rand9 | scale_param | -928.102 | -924.792 | +3.3098 | 0.9436 | yes |  |
| rand10 | scale_param | -924.792 | -1169.766 | -244.9738 | 62.8917 | no | got worse |
| rand11 | scale_param | -924.792 | -925.377 | -0.5853 | 0.1918 | no | got worse |
| rand12 | scale_param | -924.792 | -908.632 | +16.1605 | 3.5264 | yes |  |
| rand13 | scale_param | -908.632 | -884.716 | +23.9158 | 6.1540 | yes |  |
| rand14 | scale_param | -884.716 | -884.091 | +0.6252 | 0.2390 | yes |  |
| rand15 | scale_param | -884.091 | -884.175 | -0.0843 | 0.0285 | no | got worse |
| rand16 | scale_param | -884.091 | -880.821 | +3.2701 | 0.7985 | yes |  |
| rand17 | scale_param | -880.821 | -879.015 | +1.8055 | 0.5944 | yes |  |
| rand18 | scale_param | -879.015 | -860.059 | +18.9566 | 6.6060 | yes |  |
| rand19 | scale_param | -860.059 | -852.165 | +7.8938 | 3.5667 | yes |  |

## random_robust_gate (results/compare_pendulum/random_robust_gate_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -956.298 | -956.313 | -0.0146 | 0.0030 | no | got worse |
| rand1 | scale_param | -956.298 | -892.247 | +64.0514 | 4.8334 | yes |  |
| rand2 | scale_param | -892.247 | -882.273 | +9.9744 | 4.4029 | yes |  |
| rand3 | scale_param | -882.273 | -882.279 | -0.0070 | 0.0074 | no | got worse |
| rand4 | scale_param | -882.273 | -881.967 | +0.3051 | 0.1357 | yes |  |
| rand5 | scale_param | -881.967 | -881.989 | -0.0216 | 0.0118 | no | got worse |
| rand6 | scale_param | -881.967 | -818.699 | +63.2682 | 11.4614 | yes |  |
| rand7 | scale_param | -818.699 | -818.109 | +0.5903 | 1.8904 | no | gain not larger than noise |
| rand8 | scale_param | -818.699 | -802.466 | +16.2335 | 7.2712 | yes |  |
| rand9 | scale_param | -802.466 | -686.939 | +115.5265 | 62.5361 | no | held-out gate gym/Pendulum-v1/{'g': 16.0}/seeds+3000000 got worse (-1178.919 -> -1186.680) |
| rand10 | scale_param | -802.466 | -801.326 | +1.1392 | 1.3771 | no | gain not larger than noise |
| rand11 | scale_param | -802.466 | -811.172 | -8.7064 | 5.0962 | no | got worse |
| rand12 | scale_param | -802.466 | -804.386 | -1.9199 | 2.4958 | no | got worse |
| rand13 | scale_param | -802.466 | -233.867 | +568.5984 | 55.0380 | yes |  |
| rand14 | scale_param | -233.867 | -233.865 | +0.0019 | 0.0006 | yes |  |
| rand15 | scale_param | -233.865 | -233.295 | +0.5702 | 0.4016 | yes |  |
| rand16 | scale_param | -233.295 | -233.264 | +0.0310 | 0.0180 | yes |  |
| rand17 | scale_param | -233.264 | -233.234 | +0.0308 | 0.0969 | no | gain not larger than noise |
| rand18 | scale_param | -233.264 | -233.234 | +0.0307 | 0.0260 | yes |  |
| rand19 | scale_param | -233.234 | -233.274 | -0.0407 | 0.0200 | no | got worse |

## random_robust_gate (results/compare_pendulum/random_robust_gate_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1009.109 | -1009.596 | -0.4872 | 0.1142 | no | got worse |
| rand1 | scale_param | -1009.109 | -1009.133 | -0.0242 | 0.0061 | no | got worse |
| rand2 | scale_param | -1009.109 | -1013.513 | -4.4043 | 1.2419 | no | got worse |
| rand3 | scale_param | -1009.109 | -1008.880 | +0.2286 | 0.0900 | yes |  |
| rand4 | scale_param | -1008.880 | -1010.449 | -1.5690 | 0.6975 | no | got worse |
| rand5 | scale_param | -1008.880 | -1008.929 | -0.0483 | 0.0134 | no | got worse |
| rand6 | scale_param | -1008.880 | -1008.773 | +0.1074 | 0.0311 | yes |  |
| rand7 | scale_param | -1008.773 | -1008.220 | +0.5525 | 0.1412 | yes |  |
| rand8 | scale_param | -1008.220 | -940.718 | +67.5024 | 7.7601 | yes |  |
| rand9 | scale_param | -940.718 | -940.723 | -0.0056 | 0.0028 | no | got worse |
| rand10 | scale_param | -940.718 | -940.747 | -0.0294 | 0.0322 | no | got worse |
| rand11 | scale_param | -940.718 | -999.435 | -58.7175 | 8.7808 | no | got worse |
| rand12 | scale_param | -940.718 | -940.864 | -0.1456 | 0.0939 | no | got worse |
| rand13 | scale_param | -940.718 | -940.927 | -0.2087 | 0.0961 | no | got worse |
| rand14 | scale_param | -940.718 | -1013.937 | -73.2196 | 7.0369 | no | got worse |
| rand15 | scale_param | -940.718 | -942.917 | -2.1991 | 1.2119 | no | got worse |
| rand16 | scale_param | -940.718 | -945.248 | -4.5305 | 2.5015 | no | got worse |
| rand17 | scale_param | -940.718 | -940.721 | -0.0030 | 0.0014 | no | got worse |
| rand18 | scale_param | -940.718 | -940.726 | -0.0082 | 0.0072 | no | got worse |
| rand19 | scale_param | -940.718 | -933.595 | +7.1233 | 5.2372 | yes |  |

## random_robust_gate (results/compare_pendulum/random_robust_gate_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1016.682 | -1016.675 | +0.0073 | 0.0096 | no | gain not larger than noise |
| rand1 | scale_param | -1016.682 | -1045.514 | -28.8318 | 6.5929 | no | got worse |
| rand2 | scale_param | -1016.682 | -1016.679 | +0.0035 | 0.0027 | yes |  |
| rand3 | scale_param | -1016.679 | -1016.440 | +0.2385 | 0.1138 | yes |  |
| rand4 | scale_param | -1016.440 | -1018.910 | -2.4695 | 0.8936 | no | got worse |
| rand5 | scale_param | -1016.440 | -1016.197 | +0.2437 | 0.0919 | yes |  |
| rand6 | scale_param | -1016.197 | -1186.887 | -170.6907 | 47.8950 | no | got worse |
| rand7 | scale_param | -1016.197 | -957.186 | +59.0102 | 9.8434 | yes |  |
| rand8 | scale_param | -957.186 | -929.153 | +28.0331 | 8.0003 | yes |  |
| rand9 | scale_param | -929.153 | -934.348 | -5.1948 | 1.7721 | no | got worse |
| rand10 | scale_param | -929.153 | -929.140 | +0.0134 | 0.0544 | no | gain not larger than noise |
| rand11 | scale_param | -929.153 | -929.181 | -0.0280 | 0.0504 | no | got worse |
| rand12 | scale_param | -929.153 | -929.154 | -0.0006 | 0.0020 | no | got worse |
| rand13 | scale_param | -929.153 | -929.290 | -0.1370 | 0.0515 | no | got worse |
| rand14 | scale_param | -929.153 | -928.923 | +0.2301 | 0.2341 | no | gain not larger than noise |
| rand15 | scale_param | -929.153 | -993.373 | -64.2199 | 9.5074 | no | got worse |
| rand16 | scale_param | -929.153 | -915.111 | +14.0420 | 5.6394 | yes |  |
| rand17 | scale_param | -915.111 | -915.107 | +0.0047 | 0.0149 | no | gain not larger than noise |
| rand18 | scale_param | -915.111 | -911.218 | +3.8930 | 2.0246 | yes |  |
| rand19 | scale_param | -911.218 | -910.280 | +0.9384 | 0.9744 | no | gain not larger than noise |

## random_robust_gate (results/compare_pendulum/random_robust_gate_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -959.194 | -892.558 | +66.6357 | 10.8446 | yes |  |
| rand1 | scale_param | -892.558 | -889.352 | +3.2063 | 1.7945 | yes |  |
| rand2 | scale_param | -889.352 | -881.062 | +8.2902 | 4.5691 | yes |  |
| rand3 | scale_param | -881.062 | -1140.138 | -259.0765 | 83.6673 | no | got worse |
| rand4 | scale_param | -881.062 | -881.052 | +0.0095 | 0.0062 | yes |  |
| rand5 | scale_param | -881.052 | -883.709 | -2.6569 | 1.6364 | no | got worse |
| rand6 | scale_param | -881.052 | -881.057 | -0.0045 | 0.0049 | no | got worse |
| rand7 | scale_param | -881.052 | -880.656 | +0.3966 | 0.1214 | yes |  |
| rand8 | scale_param | -880.656 | -880.613 | +0.0423 | 0.0250 | yes |  |
| rand9 | scale_param | -880.613 | -813.496 | +67.1171 | 10.6989 | yes |  |
| rand10 | scale_param | -813.496 | -813.699 | -0.2024 | 0.9973 | no | got worse |
| rand11 | scale_param | -813.496 | -813.895 | -0.3993 | 0.9598 | no | got worse |
| rand12 | scale_param | -813.496 | -813.735 | -0.2384 | 0.6976 | no | got worse |
| rand13 | scale_param | -813.496 | -896.793 | -83.2968 | 8.6292 | no | got worse |
| rand14 | scale_param | -813.496 | -813.074 | +0.4220 | 0.8429 | no | gain not larger than noise |
| rand15 | scale_param | -813.496 | -777.750 | +35.7462 | 11.1369 | yes |  |
| rand16 | scale_param | -777.750 | -778.194 | -0.4437 | 1.1553 | no | got worse |
| rand17 | scale_param | -777.750 | -783.688 | -5.9378 | 2.5409 | no | got worse |
| rand18 | scale_param | -777.750 | -601.145 | +176.6045 | 47.9681 | yes |  |
| rand19 | scale_param | -601.145 | -797.975 | -196.8295 | 49.7188 | no | got worse |

## random_robust_gate (results/compare_pendulum/random_robust_gate_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1013.101 | -1013.580 | -0.4790 | 0.1602 | no | got worse |
| rand1 | scale_param | -1013.101 | -1017.332 | -4.2302 | 0.9513 | no | got worse |
| rand2 | scale_param | -1013.101 | -1013.446 | -0.3449 | 0.1271 | no | got worse |
| rand3 | scale_param | -1013.101 | -1013.222 | -0.1203 | 0.0529 | no | got worse |
| rand4 | scale_param | -1013.101 | -1013.488 | -0.3867 | 0.2482 | no | got worse |
| rand5 | scale_param | -1013.101 | -1011.544 | +1.5573 | 0.3909 | yes |  |
| rand6 | scale_param | -1011.544 | -1141.904 | -130.3601 | 49.9897 | no | got worse |
| rand7 | scale_param | -1011.544 | -1008.331 | +3.2130 | 0.5814 | yes |  |
| rand8 | scale_param | -1008.331 | -1008.277 | +0.0545 | 0.0124 | yes |  |
| rand9 | scale_param | -1008.277 | -1004.196 | +4.0808 | 0.8061 | yes |  |
| rand10 | scale_param | -1004.196 | -1004.197 | -0.0009 | 0.0003 | no | got worse |
| rand11 | scale_param | -1004.196 | -1003.945 | +0.2511 | 0.0634 | yes |  |
| rand12 | scale_param | -1003.945 | -1003.816 | +0.1290 | 0.0402 | yes |  |
| rand13 | scale_param | -1003.816 | -1003.805 | +0.0108 | 0.0040 | yes |  |
| rand14 | scale_param | -1003.805 | -1003.822 | -0.0174 | 0.0157 | no | got worse |
| rand15 | scale_param | -1003.805 | -1003.796 | +0.0087 | 0.0037 | yes |  |
| rand16 | scale_param | -1003.796 | -1003.987 | -0.1910 | 0.0526 | no | got worse |
| rand17 | scale_param | -1003.796 | -1001.706 | +2.0905 | 0.4152 | yes |  |
| rand18 | scale_param | -1001.706 | -1016.735 | -15.0296 | 2.3693 | no | got worse |
| rand19 | scale_param | -1001.706 | -1001.691 | +0.0143 | 0.0037 | yes |  |

## random_robust_gate (results/compare_pendulum/random_robust_gate_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -955.000 | -956.415 | -1.4148 | 0.4020 | no | got worse |
| rand1 | scale_param | -955.000 | -948.306 | +6.6939 | 2.6085 | yes |  |
| rand2 | scale_param | -948.306 | -949.016 | -0.7103 | 0.2594 | no | got worse |
| rand3 | scale_param | -948.306 | -889.831 | +58.4747 | 11.1893 | yes |  |
| rand4 | scale_param | -889.831 | -1059.668 | -169.8373 | 56.9684 | no | got worse |
| rand5 | scale_param | -889.831 | -889.828 | +0.0031 | 0.0027 | yes |  |
| rand6 | scale_param | -889.828 | -889.830 | -0.0022 | 0.0077 | no | got worse |
| rand7 | scale_param | -889.828 | -888.527 | +1.3006 | 0.6214 | yes |  |
| rand8 | scale_param | -888.527 | -833.018 | +55.5093 | 16.1623 | yes |  |
| rand9 | scale_param | -833.018 | -794.019 | +38.9996 | 10.3152 | yes |  |
| rand10 | scale_param | -794.019 | -794.588 | -0.5692 | 1.0130 | no | got worse |
| rand11 | scale_param | -794.019 | -793.985 | +0.0335 | 0.8997 | no | gain not larger than noise |
| rand12 | scale_param | -794.019 | -797.279 | -3.2608 | 2.6430 | no | got worse |
| rand13 | scale_param | -794.019 | -794.724 | -0.7049 | 2.0385 | no | got worse |
| rand14 | scale_param | -794.019 | -719.609 | +74.4091 | 21.5182 | yes |  |
| rand15 | scale_param | -719.609 | -552.251 | +167.3585 | 36.1192 | yes |  |
| rand16 | scale_param | -552.251 | -549.733 | +2.5177 | 69.0537 | no | gain not larger than noise |
| rand17 | scale_param | -552.251 | -576.658 | -24.4071 | 124.0856 | no | got worse |
| rand18 | scale_param | -552.251 | -569.242 | -16.9910 | 87.6972 | no | got worse |
| rand19 | scale_param | -552.251 | -876.568 | -324.3172 | 38.9768 | no | got worse |

## random (results/compare_pendulum/random_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1037.202 | -1140.013 | -102.8117 | 49.4620 | no | got worse |
| rand1 | scale_param | -1037.202 | -1036.071 | +1.1307 | 0.3461 | yes |  |
| rand2 | scale_param | -1036.071 | -1039.017 | -2.9458 | 0.6375 | no | got worse |
| rand3 | scale_param | -1036.071 | -1006.537 | +29.5339 | 6.7701 | yes |  |
| rand4 | scale_param | -1006.537 | -994.817 | +11.7204 | 3.9210 | yes |  |
| rand5 | scale_param | -994.817 | -995.117 | -0.3009 | 0.1215 | no | got worse |
| rand6 | scale_param | -994.817 | -1010.160 | -15.3433 | 4.5093 | no | got worse |
| rand7 | scale_param | -994.817 | -994.840 | -0.0235 | 0.0156 | no | got worse |
| rand8 | scale_param | -994.817 | -994.555 | +0.2619 | 0.1000 | yes |  |
| rand9 | scale_param | -994.555 | -994.758 | -0.2036 | 0.0776 | no | got worse |
| rand10 | scale_param | -994.555 | -994.322 | +0.2332 | 0.0989 | yes |  |
| rand11 | scale_param | -994.322 | -994.314 | +0.0080 | 0.0037 | yes |  |
| rand12 | scale_param | -994.314 | -994.348 | -0.0346 | 0.0288 | no | got worse |
| rand13 | scale_param | -994.314 | -993.345 | +0.9681 | 0.2965 | yes |  |
| rand14 | scale_param | -993.345 | -993.584 | -0.2384 | 0.0635 | no | got worse |
| rand15 | scale_param | -993.345 | -993.277 | +0.0687 | 0.0223 | yes |  |
| rand16 | scale_param | -993.277 | -993.350 | -0.0730 | 0.0227 | no | got worse |
| rand17 | scale_param | -993.277 | -1027.270 | -33.9927 | 9.9083 | no | got worse |
| rand18 | scale_param | -993.277 | -993.098 | +0.1790 | 0.0544 | yes |  |
| rand19 | scale_param | -993.098 | -993.140 | -0.0420 | 0.0142 | no | got worse |

## random (results/compare_pendulum/random_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -934.726 | -934.271 | +0.4546 | 0.1147 | yes |  |
| rand1 | scale_param | -934.271 | -635.669 | +298.6023 | 67.0830 | yes |  |
| rand2 | scale_param | -635.669 | -648.951 | -13.2820 | 5.8234 | no | got worse |
| rand3 | scale_param | -635.669 | -622.982 | +12.6869 | 3.2623 | yes |  |
| rand4 | scale_param | -622.982 | -615.165 | +7.8166 | 7.4200 | yes |  |
| rand5 | scale_param | -615.165 | -642.253 | -27.0875 | 16.8167 | no | got worse |
| rand6 | scale_param | -615.165 | -618.106 | -2.9410 | 6.6315 | no | got worse |
| rand7 | scale_param | -615.165 | -621.275 | -6.1097 | 7.1637 | no | got worse |
| rand8 | scale_param | -615.165 | -865.235 | -250.0698 | 14.3661 | no | got worse |
| rand9 | scale_param | -615.165 | -614.693 | +0.4724 | 0.5706 | no | gain not larger than noise |
| rand10 | scale_param | -615.165 | -614.208 | +0.9573 | 0.4693 | yes |  |
| rand11 | scale_param | -614.208 | -609.019 | +5.1883 | 2.3991 | yes |  |
| rand12 | scale_param | -609.019 | -610.105 | -1.0854 | 1.0503 | no | got worse |
| rand13 | scale_param | -609.019 | -608.978 | +0.0411 | 0.3046 | no | gain not larger than noise |
| rand14 | scale_param | -609.019 | -1124.736 | -515.7166 | 18.8160 | no | got worse |
| rand15 | scale_param | -609.019 | -611.950 | -2.9303 | 1.0214 | no | got worse |
| rand16 | scale_param | -609.019 | -611.341 | -2.3220 | 1.2903 | no | got worse |
| rand17 | scale_param | -609.019 | -608.358 | +0.6615 | 0.5983 | yes |  |
| rand18 | scale_param | -608.358 | -607.490 | +0.8677 | 0.7012 | yes |  |
| rand19 | scale_param | -607.490 | -623.854 | -16.3640 | 7.4931 | no | got worse |

## random (results/compare_pendulum/random_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -935.193 | -993.506 | -58.3128 | 11.0748 | no | got worse |
| rand1 | scale_param | -935.193 | -938.476 | -3.2828 | 1.6499 | no | got worse |
| rand2 | scale_param | -935.193 | -935.606 | -0.4127 | 0.1644 | no | got worse |
| rand3 | scale_param | -935.193 | -934.854 | +0.3391 | 0.1013 | yes |  |
| rand4 | scale_param | -934.854 | -1003.212 | -68.3579 | 9.4129 | no | got worse |
| rand5 | scale_param | -934.854 | -931.514 | +3.3400 | 1.1213 | yes |  |
| rand6 | scale_param | -931.514 | -930.123 | +1.3907 | 0.7376 | yes |  |
| rand7 | scale_param | -930.123 | -929.891 | +0.2320 | 0.1090 | yes |  |
| rand8 | scale_param | -929.891 | -929.890 | +0.0013 | 0.0013 | no | gain not larger than noise |
| rand9 | scale_param | -929.891 | -894.979 | +34.9123 | 13.3070 | yes |  |
| rand10 | scale_param | -894.979 | -894.646 | +0.3331 | 0.1625 | yes |  |
| rand11 | scale_param | -894.646 | -894.655 | -0.0093 | 0.0033 | no | got worse |
| rand12 | scale_param | -894.646 | -894.797 | -0.1515 | 0.0445 | no | got worse |
| rand13 | scale_param | -894.646 | -937.265 | -42.6188 | 16.4551 | no | got worse |
| rand14 | scale_param | -894.646 | -899.328 | -4.6817 | 0.8839 | no | got worse |
| rand15 | scale_param | -894.646 | -868.597 | +26.0485 | 9.6801 | yes |  |
| rand16 | scale_param | -868.597 | -868.390 | +0.2070 | 0.2488 | no | gain not larger than noise |
| rand17 | scale_param | -868.597 | -870.544 | -1.9470 | 1.4235 | no | got worse |
| rand18 | scale_param | -868.597 | -847.810 | +20.7877 | 5.4160 | yes |  |
| rand19 | scale_param | -847.810 | -847.676 | +0.1342 | 0.0724 | yes |  |

## random (results/compare_pendulum/random_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -931.121 | -930.795 | +0.3260 | 0.0792 | yes |  |
| rand1 | scale_param | -930.795 | -924.249 | +6.5463 | 45.3506 | no | gain not larger than noise |
| rand2 | scale_param | -930.795 | -931.167 | -0.3713 | 0.2164 | no | got worse |
| rand3 | scale_param | -930.795 | -930.880 | -0.0845 | 0.0224 | no | got worse |
| rand4 | scale_param | -930.795 | -928.588 | +2.2070 | 0.7633 | yes |  |
| rand5 | scale_param | -928.588 | -928.536 | +0.0528 | 0.0176 | yes |  |
| rand6 | scale_param | -928.536 | -928.976 | -0.4402 | 0.1546 | no | got worse |
| rand7 | scale_param | -928.536 | -928.102 | +0.4337 | 0.1542 | yes |  |
| rand8 | scale_param | -928.102 | -1038.212 | -110.1104 | 61.5667 | no | got worse |
| rand9 | scale_param | -928.102 | -924.792 | +3.3098 | 0.9436 | yes |  |
| rand10 | scale_param | -924.792 | -1169.766 | -244.9738 | 62.8917 | no | got worse |
| rand11 | scale_param | -924.792 | -925.377 | -0.5853 | 0.1918 | no | got worse |
| rand12 | scale_param | -924.792 | -908.632 | +16.1605 | 3.5264 | yes |  |
| rand13 | scale_param | -908.632 | -884.716 | +23.9158 | 6.1540 | yes |  |
| rand14 | scale_param | -884.716 | -884.091 | +0.6252 | 0.2390 | yes |  |
| rand15 | scale_param | -884.091 | -884.175 | -0.0843 | 0.0285 | no | got worse |
| rand16 | scale_param | -884.091 | -880.821 | +3.2701 | 0.7985 | yes |  |
| rand17 | scale_param | -880.821 | -879.015 | +1.8055 | 0.5944 | yes |  |
| rand18 | scale_param | -879.015 | -860.059 | +18.9566 | 6.6060 | yes |  |
| rand19 | scale_param | -860.059 | -852.165 | +7.8938 | 3.5667 | yes |  |

## random (results/compare_pendulum/random_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -956.298 | -956.313 | -0.0146 | 0.0030 | no | got worse |
| rand1 | scale_param | -956.298 | -892.247 | +64.0514 | 4.8334 | yes |  |
| rand2 | scale_param | -892.247 | -882.273 | +9.9744 | 4.4029 | yes |  |
| rand3 | scale_param | -882.273 | -882.279 | -0.0070 | 0.0074 | no | got worse |
| rand4 | scale_param | -882.273 | -881.967 | +0.3051 | 0.1357 | yes |  |
| rand5 | scale_param | -881.967 | -881.989 | -0.0216 | 0.0118 | no | got worse |
| rand6 | scale_param | -881.967 | -818.699 | +63.2682 | 11.4614 | yes |  |
| rand7 | scale_param | -818.699 | -818.109 | +0.5903 | 1.8904 | no | gain not larger than noise |
| rand8 | scale_param | -818.699 | -802.466 | +16.2335 | 7.2712 | yes |  |
| rand9 | scale_param | -802.466 | -686.939 | +115.5265 | 62.5361 | yes |  |
| rand10 | scale_param | -686.939 | -706.508 | -19.5686 | 83.9816 | no | got worse |
| rand11 | scale_param | -686.939 | -657.306 | +29.6333 | 99.4892 | no | gain not larger than noise |
| rand12 | scale_param | -686.939 | -681.316 | +5.6229 | 105.1864 | no | gain not larger than noise |
| rand13 | scale_param | -686.939 | -233.276 | +453.6633 | 51.2677 | yes |  |
| rand14 | scale_param | -233.276 | -233.276 | +0.0004 | 0.0037 | no | gain not larger than noise |
| rand15 | scale_param | -233.276 | -245.668 | -12.3917 | 16.5057 | no | got worse |
| rand16 | scale_param | -233.276 | -233.228 | +0.0483 | 0.0323 | yes |  |
| rand17 | scale_param | -233.228 | -233.196 | +0.0314 | 0.0761 | no | gain not larger than noise |
| rand18 | scale_param | -233.228 | -233.243 | -0.0153 | 0.1010 | no | got worse |
| rand19 | scale_param | -233.228 | -233.264 | -0.0359 | 0.0205 | no | got worse |

## random (results/compare_pendulum/random_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1009.109 | -1009.596 | -0.4872 | 0.1142 | no | got worse |
| rand1 | scale_param | -1009.109 | -1009.133 | -0.0242 | 0.0061 | no | got worse |
| rand2 | scale_param | -1009.109 | -1013.513 | -4.4043 | 1.2419 | no | got worse |
| rand3 | scale_param | -1009.109 | -1008.880 | +0.2286 | 0.0900 | yes |  |
| rand4 | scale_param | -1008.880 | -1010.449 | -1.5690 | 0.6975 | no | got worse |
| rand5 | scale_param | -1008.880 | -1008.929 | -0.0483 | 0.0134 | no | got worse |
| rand6 | scale_param | -1008.880 | -1008.773 | +0.1074 | 0.0311 | yes |  |
| rand7 | scale_param | -1008.773 | -1008.220 | +0.5525 | 0.1412 | yes |  |
| rand8 | scale_param | -1008.220 | -940.718 | +67.5024 | 7.7601 | yes |  |
| rand9 | scale_param | -940.718 | -940.723 | -0.0056 | 0.0028 | no | got worse |
| rand10 | scale_param | -940.718 | -940.747 | -0.0294 | 0.0322 | no | got worse |
| rand11 | scale_param | -940.718 | -999.435 | -58.7175 | 8.7808 | no | got worse |
| rand12 | scale_param | -940.718 | -940.864 | -0.1456 | 0.0939 | no | got worse |
| rand13 | scale_param | -940.718 | -940.927 | -0.2087 | 0.0961 | no | got worse |
| rand14 | scale_param | -940.718 | -1013.937 | -73.2196 | 7.0369 | no | got worse |
| rand15 | scale_param | -940.718 | -942.917 | -2.1991 | 1.2119 | no | got worse |
| rand16 | scale_param | -940.718 | -945.248 | -4.5305 | 2.5015 | no | got worse |
| rand17 | scale_param | -940.718 | -940.721 | -0.0030 | 0.0014 | no | got worse |
| rand18 | scale_param | -940.718 | -940.726 | -0.0082 | 0.0072 | no | got worse |
| rand19 | scale_param | -940.718 | -933.595 | +7.1233 | 5.2372 | yes |  |

## random (results/compare_pendulum/random_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1016.682 | -1016.675 | +0.0073 | 0.0096 | no | gain not larger than noise |
| rand1 | scale_param | -1016.682 | -1045.514 | -28.8318 | 6.5929 | no | got worse |
| rand2 | scale_param | -1016.682 | -1016.679 | +0.0035 | 0.0027 | yes |  |
| rand3 | scale_param | -1016.679 | -1016.440 | +0.2385 | 0.1138 | yes |  |
| rand4 | scale_param | -1016.440 | -1018.910 | -2.4695 | 0.8936 | no | got worse |
| rand5 | scale_param | -1016.440 | -1016.197 | +0.2437 | 0.0919 | yes |  |
| rand6 | scale_param | -1016.197 | -1186.887 | -170.6907 | 47.8950 | no | got worse |
| rand7 | scale_param | -1016.197 | -957.186 | +59.0102 | 9.8434 | yes |  |
| rand8 | scale_param | -957.186 | -929.153 | +28.0331 | 8.0003 | yes |  |
| rand9 | scale_param | -929.153 | -934.348 | -5.1948 | 1.7721 | no | got worse |
| rand10 | scale_param | -929.153 | -929.140 | +0.0134 | 0.0544 | no | gain not larger than noise |
| rand11 | scale_param | -929.153 | -929.181 | -0.0280 | 0.0504 | no | got worse |
| rand12 | scale_param | -929.153 | -929.154 | -0.0006 | 0.0020 | no | got worse |
| rand13 | scale_param | -929.153 | -929.290 | -0.1370 | 0.0515 | no | got worse |
| rand14 | scale_param | -929.153 | -928.923 | +0.2301 | 0.2341 | no | gain not larger than noise |
| rand15 | scale_param | -929.153 | -993.373 | -64.2199 | 9.5074 | no | got worse |
| rand16 | scale_param | -929.153 | -915.111 | +14.0420 | 5.6394 | yes |  |
| rand17 | scale_param | -915.111 | -915.107 | +0.0047 | 0.0149 | no | gain not larger than noise |
| rand18 | scale_param | -915.111 | -911.218 | +3.8930 | 2.0246 | yes |  |
| rand19 | scale_param | -911.218 | -910.280 | +0.9384 | 0.9744 | no | gain not larger than noise |

## random (results/compare_pendulum/random_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -959.194 | -892.558 | +66.6357 | 10.8446 | yes |  |
| rand1 | scale_param | -892.558 | -889.352 | +3.2063 | 1.7945 | yes |  |
| rand2 | scale_param | -889.352 | -881.062 | +8.2902 | 4.5691 | yes |  |
| rand3 | scale_param | -881.062 | -1140.138 | -259.0765 | 83.6673 | no | got worse |
| rand4 | scale_param | -881.062 | -881.052 | +0.0095 | 0.0062 | yes |  |
| rand5 | scale_param | -881.052 | -883.709 | -2.6569 | 1.6364 | no | got worse |
| rand6 | scale_param | -881.052 | -881.057 | -0.0045 | 0.0049 | no | got worse |
| rand7 | scale_param | -881.052 | -880.656 | +0.3966 | 0.1214 | yes |  |
| rand8 | scale_param | -880.656 | -880.613 | +0.0423 | 0.0250 | yes |  |
| rand9 | scale_param | -880.613 | -813.496 | +67.1171 | 10.6989 | yes |  |
| rand10 | scale_param | -813.496 | -813.699 | -0.2024 | 0.9973 | no | got worse |
| rand11 | scale_param | -813.496 | -813.895 | -0.3993 | 0.9598 | no | got worse |
| rand12 | scale_param | -813.496 | -813.735 | -0.2384 | 0.6976 | no | got worse |
| rand13 | scale_param | -813.496 | -896.793 | -83.2968 | 8.6292 | no | got worse |
| rand14 | scale_param | -813.496 | -813.074 | +0.4220 | 0.8429 | no | gain not larger than noise |
| rand15 | scale_param | -813.496 | -777.750 | +35.7462 | 11.1369 | yes |  |
| rand16 | scale_param | -777.750 | -778.194 | -0.4437 | 1.1553 | no | got worse |
| rand17 | scale_param | -777.750 | -783.688 | -5.9378 | 2.5409 | no | got worse |
| rand18 | scale_param | -777.750 | -601.145 | +176.6045 | 47.9681 | yes |  |
| rand19 | scale_param | -601.145 | -797.975 | -196.8295 | 49.7188 | no | got worse |

## random (results/compare_pendulum/random_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1013.101 | -1013.580 | -0.4790 | 0.1602 | no | got worse |
| rand1 | scale_param | -1013.101 | -1017.332 | -4.2302 | 0.9513 | no | got worse |
| rand2 | scale_param | -1013.101 | -1013.446 | -0.3449 | 0.1271 | no | got worse |
| rand3 | scale_param | -1013.101 | -1013.222 | -0.1203 | 0.0529 | no | got worse |
| rand4 | scale_param | -1013.101 | -1013.488 | -0.3867 | 0.2482 | no | got worse |
| rand5 | scale_param | -1013.101 | -1011.544 | +1.5573 | 0.3909 | yes |  |
| rand6 | scale_param | -1011.544 | -1141.904 | -130.3601 | 49.9897 | no | got worse |
| rand7 | scale_param | -1011.544 | -1008.331 | +3.2130 | 0.5814 | yes |  |
| rand8 | scale_param | -1008.331 | -1008.277 | +0.0545 | 0.0124 | yes |  |
| rand9 | scale_param | -1008.277 | -1004.196 | +4.0808 | 0.8061 | yes |  |
| rand10 | scale_param | -1004.196 | -1004.197 | -0.0009 | 0.0003 | no | got worse |
| rand11 | scale_param | -1004.196 | -1003.945 | +0.2511 | 0.0634 | yes |  |
| rand12 | scale_param | -1003.945 | -1003.816 | +0.1290 | 0.0402 | yes |  |
| rand13 | scale_param | -1003.816 | -1003.805 | +0.0108 | 0.0040 | yes |  |
| rand14 | scale_param | -1003.805 | -1003.822 | -0.0174 | 0.0157 | no | got worse |
| rand15 | scale_param | -1003.805 | -1003.796 | +0.0087 | 0.0037 | yes |  |
| rand16 | scale_param | -1003.796 | -1003.987 | -0.1910 | 0.0526 | no | got worse |
| rand17 | scale_param | -1003.796 | -1001.706 | +2.0905 | 0.4152 | yes |  |
| rand18 | scale_param | -1001.706 | -1016.735 | -15.0296 | 2.3693 | no | got worse |
| rand19 | scale_param | -1001.706 | -1001.691 | +0.0143 | 0.0037 | yes |  |

## random (results/compare_pendulum/random_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -955.000 | -956.415 | -1.4148 | 0.4020 | no | got worse |
| rand1 | scale_param | -955.000 | -948.306 | +6.6939 | 2.6085 | yes |  |
| rand2 | scale_param | -948.306 | -949.016 | -0.7103 | 0.2594 | no | got worse |
| rand3 | scale_param | -948.306 | -889.831 | +58.4747 | 11.1893 | yes |  |
| rand4 | scale_param | -889.831 | -1059.668 | -169.8373 | 56.9684 | no | got worse |
| rand5 | scale_param | -889.831 | -889.828 | +0.0031 | 0.0027 | yes |  |
| rand6 | scale_param | -889.828 | -889.830 | -0.0022 | 0.0077 | no | got worse |
| rand7 | scale_param | -889.828 | -888.527 | +1.3006 | 0.6214 | yes |  |
| rand8 | scale_param | -888.527 | -833.018 | +55.5093 | 16.1623 | yes |  |
| rand9 | scale_param | -833.018 | -794.019 | +38.9996 | 10.3152 | yes |  |
| rand10 | scale_param | -794.019 | -794.588 | -0.5692 | 1.0130 | no | got worse |
| rand11 | scale_param | -794.019 | -793.985 | +0.0335 | 0.8997 | no | gain not larger than noise |
| rand12 | scale_param | -794.019 | -797.279 | -3.2608 | 2.6430 | no | got worse |
| rand13 | scale_param | -794.019 | -794.724 | -0.7049 | 2.0385 | no | got worse |
| rand14 | scale_param | -794.019 | -719.609 | +74.4091 | 21.5182 | yes |  |
| rand15 | scale_param | -719.609 | -552.251 | +167.3585 | 36.1192 | yes |  |
| rand16 | scale_param | -552.251 | -549.733 | +2.5177 | 69.0537 | no | gain not larger than noise |
| rand17 | scale_param | -552.251 | -576.658 | -24.4071 | 124.0856 | no | got worse |
| rand18 | scale_param | -552.251 | -569.242 | -16.9910 | 87.6972 | no | got worse |
| rand19 | scale_param | -552.251 | -876.568 | -324.3172 | 38.9768 | no | got worse |

## v1_robust_gate (results/compare_pendulum/v1_robust_gate_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1037.202 | -987.831 | +49.3703 | 12.1068 | yes |  |
| scale_output:k=1.5 | scale_output | -987.831 | -940.786 | +47.0456 | 10.9304 | yes |  |
| scale_output:k=2.0 | scale_output | -940.786 | -794.495 | +146.2909 | 97.9941 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -794.495 | -186.999 | +607.4956 | 106.8173 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -186.999 | -794.495 | -607.4956 | 106.8173 | no | got worse |

## v1_robust_gate (results/compare_pendulum/v1_robust_gate_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -934.726 | -886.104 | +48.6212 | 9.2264 | yes |  |
| scale_output:k=1.5 | scale_output | -886.104 | -850.117 | +35.9874 | 7.1954 | yes |  |
| scale_output:k=2.0 | scale_output | -850.117 | -769.317 | +80.7997 | 66.4384 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -769.317 | -167.764 | +601.5531 | 56.8756 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -167.764 | -769.317 | -601.5531 | 56.8756 | no | got worse |

## v1_robust_gate (results/compare_pendulum/v1_robust_gate_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -935.193 | -899.256 | +35.9367 | 15.0684 | yes |  |
| scale_output:k=1.5 | scale_output | -899.256 | -848.383 | +50.8737 | 13.6037 | yes |  |
| scale_output:k=2.0 | scale_output | -848.383 | -751.706 | +96.6768 | 74.7104 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -751.706 | -187.796 | +563.9096 | 100.4619 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -187.796 | -751.706 | -563.9096 | 100.4619 | no | got worse |

## v1_robust_gate (results/compare_pendulum/v1_robust_gate_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -931.121 | -887.669 | +43.4524 | 9.3115 | yes |  |
| scale_output:k=1.5 | scale_output | -887.669 | -840.301 | +47.3679 | 10.1718 | yes |  |
| scale_output:k=2.0 | scale_output | -840.301 | -820.186 | +20.1148 | 27.5136 | no | gain not larger than noise |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -840.301 | -162.735 | +677.5658 | 66.9075 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -162.735 | -840.301 | -677.5658 | 66.9075 | no | got worse |

## v1_robust_gate (results/compare_pendulum/v1_robust_gate_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -956.298 | -914.582 | +41.7164 | 9.9634 | yes |  |
| scale_output:k=1.5 | scale_output | -914.582 | -867.724 | +46.8581 | 11.0133 | yes |  |
| scale_output:k=2.0 | scale_output | -867.724 | -786.476 | +81.2478 | 33.8466 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -786.476 | -216.828 | +569.6483 | 114.8442 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -216.828 | -786.476 | -569.6483 | 114.8442 | no | got worse |

## v1_robust_gate (results/compare_pendulum/v1_robust_gate_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1009.109 | -959.612 | +49.4969 | 6.6838 | yes |  |
| scale_output:k=1.5 | scale_output | -959.612 | -914.609 | +45.0029 | 10.2764 | yes |  |
| scale_output:k=2.0 | scale_output | -914.609 | -838.448 | +76.1611 | 58.4425 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -838.448 | -164.017 | +674.4312 | 93.3729 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -164.017 | -838.448 | -674.4312 | 93.3729 | no | got worse |

## v1_robust_gate (results/compare_pendulum/v1_robust_gate_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1016.682 | -972.837 | +43.8456 | 12.4512 | yes |  |
| scale_output:k=1.5 | scale_output | -972.837 | -921.937 | +50.8998 | 9.8719 | yes |  |
| scale_output:k=2.0 | scale_output | -921.937 | -899.502 | +22.4350 | 31.6537 | no | gain not larger than noise |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -921.937 | -202.838 | +719.0992 | 72.0268 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -202.838 | -921.937 | -719.0992 | 72.0268 | no | got worse |

## v1_robust_gate (results/compare_pendulum/v1_robust_gate_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -959.194 | -914.444 | +44.7499 | 9.2914 | yes |  |
| scale_output:k=1.5 | scale_output | -914.444 | -868.648 | +45.7960 | 14.1456 | yes |  |
| scale_output:k=2.0 | scale_output | -868.648 | -794.776 | +73.8719 | 54.3697 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -794.776 | -184.829 | +609.9466 | 69.8718 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -184.829 | -794.776 | -609.9466 | 69.8718 | no | got worse |

## v1_robust_gate (results/compare_pendulum/v1_robust_gate_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1013.101 | -971.286 | +41.8157 | 9.3623 | yes |  |
| scale_output:k=1.5 | scale_output | -971.286 | -919.834 | +51.4516 | 8.0609 | yes |  |
| scale_output:k=2.0 | scale_output | -919.834 | -840.189 | +79.6452 | 49.2821 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -840.189 | -198.101 | +642.0875 | 78.7499 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -198.101 | -840.189 | -642.0875 | 78.7499 | no | got worse |

## v1_robust_gate (results/compare_pendulum/v1_robust_gate_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -955.000 | -909.346 | +45.6541 | 9.5352 | yes |  |
| scale_output:k=1.5 | scale_output | -909.346 | -867.603 | +41.7423 | 7.8046 | yes |  |
| scale_output:k=2.0 | scale_output | -867.603 | -736.929 | +130.6741 | 81.1045 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -736.929 | -175.812 | +561.1170 | 122.7684 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -175.812 | -736.929 | -561.1170 | 122.7684 | no | got worse |

## v1 (results/compare_pendulum/v1_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1037.202 | -987.831 | +49.3703 | 12.1068 | yes |  |
| scale_output:k=1.5 | scale_output | -987.831 | -940.786 | +47.0456 | 10.9304 | yes |  |
| scale_output:k=2.0 | scale_output | -940.786 | -794.495 | +146.2909 | 97.9941 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -794.495 | -186.999 | +607.4956 | 106.8173 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -186.999 | -794.495 | -607.4956 | 106.8173 | no | got worse |

## v1 (results/compare_pendulum/v1_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -934.726 | -886.104 | +48.6212 | 9.2264 | yes |  |
| scale_output:k=1.5 | scale_output | -886.104 | -850.117 | +35.9874 | 7.1954 | yes |  |
| scale_output:k=2.0 | scale_output | -850.117 | -769.317 | +80.7997 | 66.4384 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -769.317 | -167.764 | +601.5531 | 56.8756 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -167.764 | -769.317 | -601.5531 | 56.8756 | no | got worse |

## v1 (results/compare_pendulum/v1_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -935.193 | -899.256 | +35.9367 | 15.0684 | yes |  |
| scale_output:k=1.5 | scale_output | -899.256 | -848.383 | +50.8737 | 13.6037 | yes |  |
| scale_output:k=2.0 | scale_output | -848.383 | -751.706 | +96.6768 | 74.7104 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -751.706 | -187.796 | +563.9096 | 100.4619 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -187.796 | -751.706 | -563.9096 | 100.4619 | no | got worse |

## v1 (results/compare_pendulum/v1_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -931.121 | -887.669 | +43.4524 | 9.3115 | yes |  |
| scale_output:k=1.5 | scale_output | -887.669 | -840.301 | +47.3679 | 10.1718 | yes |  |
| scale_output:k=2.0 | scale_output | -840.301 | -820.186 | +20.1148 | 27.5136 | no | gain not larger than noise |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -840.301 | -162.735 | +677.5658 | 66.9075 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -162.735 | -840.301 | -677.5658 | 66.9075 | no | got worse |

## v1 (results/compare_pendulum/v1_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -956.298 | -914.582 | +41.7164 | 9.9634 | yes |  |
| scale_output:k=1.5 | scale_output | -914.582 | -867.724 | +46.8581 | 11.0133 | yes |  |
| scale_output:k=2.0 | scale_output | -867.724 | -786.476 | +81.2478 | 33.8466 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -786.476 | -216.828 | +569.6483 | 114.8442 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -216.828 | -786.476 | -569.6483 | 114.8442 | no | got worse |

## v1 (results/compare_pendulum/v1_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1009.109 | -959.612 | +49.4969 | 6.6838 | yes |  |
| scale_output:k=1.5 | scale_output | -959.612 | -914.609 | +45.0029 | 10.2764 | yes |  |
| scale_output:k=2.0 | scale_output | -914.609 | -838.448 | +76.1611 | 58.4425 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -838.448 | -164.017 | +674.4312 | 93.3729 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -164.017 | -838.448 | -674.4312 | 93.3729 | no | got worse |

## v1 (results/compare_pendulum/v1_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1016.682 | -972.837 | +43.8456 | 12.4512 | yes |  |
| scale_output:k=1.5 | scale_output | -972.837 | -921.937 | +50.8998 | 9.8719 | yes |  |
| scale_output:k=2.0 | scale_output | -921.937 | -899.502 | +22.4350 | 31.6537 | no | gain not larger than noise |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -921.937 | -202.838 | +719.0992 | 72.0268 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -202.838 | -921.937 | -719.0992 | 72.0268 | no | got worse |

## v1 (results/compare_pendulum/v1_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -959.194 | -914.444 | +44.7499 | 9.2914 | yes |  |
| scale_output:k=1.5 | scale_output | -914.444 | -868.648 | +45.7960 | 14.1456 | yes |  |
| scale_output:k=2.0 | scale_output | -868.648 | -794.776 | +73.8719 | 54.3697 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -794.776 | -184.829 | +609.9466 | 69.8718 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -184.829 | -794.776 | -609.9466 | 69.8718 | no | got worse |

## v1 (results/compare_pendulum/v1_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1013.101 | -971.286 | +41.8157 | 9.3623 | yes |  |
| scale_output:k=1.5 | scale_output | -971.286 | -919.834 | +51.4516 | 8.0609 | yes |  |
| scale_output:k=2.0 | scale_output | -919.834 | -840.189 | +79.6452 | 49.2821 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -840.189 | -198.101 | +642.0875 | 78.7499 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -198.101 | -840.189 | -642.0875 | 78.7499 | no | got worse |

## v1 (results/compare_pendulum/v1_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -955.000 | -909.346 | +45.6541 | 9.5352 | yes |  |
| scale_output:k=1.5 | scale_output | -909.346 | -867.603 | +41.7423 | 7.8046 | yes |  |
| scale_output:k=2.0 | scale_output | -867.603 | -736.929 | +130.6741 | 81.1045 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -736.929 | -175.812 | +561.1170 | 122.7684 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -175.812 | -736.929 | -561.1170 | 122.7684 | no | got worse |

## v2_robust_gate (results/compare_pendulum/v2_robust_gate_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -1037.202 | -914.450 | +122.7515 | 9.6758 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -914.450 | -186.940 | +727.5100 | 52.1859 | yes |  |

## v2_robust_gate (results/compare_pendulum/v2_robust_gate_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -934.726 | -824.805 | +109.9211 | 11.2900 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -824.805 | -167.781 | +657.0231 | 68.5094 | yes |  |

## v2_robust_gate (results/compare_pendulum/v2_robust_gate_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -935.193 | -826.958 | +108.2348 | 16.3092 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -826.958 | -188.382 | +638.5758 | 73.2865 | yes |  |

## v2_robust_gate (results/compare_pendulum/v2_robust_gate_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -931.121 | -817.786 | +113.3356 | 10.1788 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -817.786 | -162.770 | +655.0155 | 68.3028 | yes |  |

## v2_robust_gate (results/compare_pendulum/v2_robust_gate_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -956.298 | -843.284 | +113.0139 | 12.7285 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -843.284 | -184.683 | +658.6012 | 58.3982 | yes |  |

## v2_robust_gate (results/compare_pendulum/v2_robust_gate_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -1009.109 | -885.348 | +123.7605 | 12.3572 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -885.348 | -163.987 | +721.3613 | 49.6407 | yes |  |

## v2_robust_gate (results/compare_pendulum/v2_robust_gate_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -1016.682 | -901.692 | +114.9900 | 13.2364 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -901.692 | -202.853 | +698.8396 | 67.7757 | yes |  |

## v2_robust_gate (results/compare_pendulum/v2_robust_gate_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -959.194 | -847.890 | +111.3036 | 14.7707 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -847.890 | -184.761 | +663.1294 | 79.9763 | yes |  |

## v2_robust_gate (results/compare_pendulum/v2_robust_gate_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -1013.101 | -893.117 | +119.9842 | 8.3417 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -893.117 | -198.041 | +695.0767 | 53.9019 | yes |  |

## v2_robust_gate (results/compare_pendulum/v2_robust_gate_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -955.000 | -837.420 | +117.5801 | 15.0987 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -837.420 | -175.818 | +661.6019 | 57.7562 | yes |  |

## v2 (results/compare_pendulum/v2_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -1037.202 | -914.450 | +122.7515 | 9.6758 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -914.450 | -186.940 | +727.5100 | 52.1859 | yes |  |

## v2 (results/compare_pendulum/v2_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -934.726 | -824.805 | +109.9211 | 11.2900 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -824.805 | -167.781 | +657.0231 | 68.5094 | yes |  |

## v2 (results/compare_pendulum/v2_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -935.193 | -826.958 | +108.2348 | 16.3092 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -826.958 | -188.382 | +638.5758 | 73.2865 | yes |  |

## v2 (results/compare_pendulum/v2_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -931.121 | -817.786 | +113.3356 | 10.1788 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -817.786 | -162.770 | +655.0155 | 68.3028 | yes |  |

## v2 (results/compare_pendulum/v2_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -956.298 | -843.284 | +113.0139 | 12.7285 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -843.284 | -184.683 | +658.6012 | 58.3982 | yes |  |

## v2 (results/compare_pendulum/v2_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -1009.109 | -885.348 | +123.7605 | 12.3572 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -885.348 | -163.987 | +721.3613 | 49.6407 | yes |  |

## v2 (results/compare_pendulum/v2_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -1016.682 | -901.692 | +114.9900 | 13.2364 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -901.692 | -202.853 | +698.8396 | 67.7757 | yes |  |

## v2 (results/compare_pendulum/v2_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -959.194 | -847.890 | +111.3036 | 14.7707 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -847.890 | -184.761 | +663.1294 | 79.9763 | yes |  |

## v2 (results/compare_pendulum/v2_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -1013.101 | -893.117 | +119.9842 | 8.3417 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -893.117 | -198.041 | +695.0767 | 53.9019 | yes |  |

## v2 (results/compare_pendulum/v2_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=2.0 | scale_output | -955.000 | -837.420 | +117.5801 | 15.0987 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -837.420 | -175.818 | +661.6019 | 57.7562 | yes |  |

## v2_search (results/compare_pendulum/v2_search_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| bundle:search | bundle | -1037.202 | -186.258 | +850.9436 | 60.8735 | yes |  |

## v2_search (results/compare_pendulum/v2_search_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| bundle:search | bundle | -934.726 | -172.517 | +762.2083 | 73.9163 | yes |  |

## v2_search (results/compare_pendulum/v2_search_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| bundle:search | bundle | -935.193 | -187.279 | +747.9137 | 88.5957 | yes |  |

## v2_search (results/compare_pendulum/v2_search_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| bundle:search | bundle | -931.121 | -162.352 | +768.7696 | 74.9091 | yes |  |

## v2_search (results/compare_pendulum/v2_search_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| bundle:search | bundle | -956.298 | -217.519 | +738.7797 | 111.4000 | yes |  |

## v2_search (results/compare_pendulum/v2_search_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| bundle:search | bundle | -1009.109 | -162.957 | +846.1519 | 59.6827 | yes |  |

## v2_search (results/compare_pendulum/v2_search_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| bundle:search | bundle | -1016.682 | -202.222 | +814.4604 | 78.4625 | yes |  |

## v2_search (results/compare_pendulum/v2_search_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| bundle:search | bundle | -959.194 | -184.079 | +775.1148 | 93.4333 | yes |  |

## v2_search (results/compare_pendulum/v2_search_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| bundle:search | bundle | -1013.101 | -197.064 | +816.0374 | 61.1467 | yes |  |

## v2_search (results/compare_pendulum/v2_search_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| bundle:search | bundle | -955.000 | -175.231 | +779.7688 | 71.9535 | yes |  |
