# Results

Mean +- std across runs (each run itself averages its seeds). 'rollout sets used' counts (policy, seed) evaluations paid for while tuning, a measure of cost.

## gym/Pendulum-v1/{'g': 10.0}/seeds+2000000

| run | n runs | return start | return end | weights changed | edits kept | rollout sets used |
|---|---|---|---|---|---|---|
| fit_pinned | 10 | -152.002 +- 5.034 | -158.745 +- 4.836 | 0.00% | 1.5 | 80 |
| fit | 10 | -152.002 +- 5.034 | -158.825 +- 4.796 | 0.00% | 1.5 | 80 |
| random_am_rule | 10 | -152.002 +- 5.034 | -212.837 +- 179.230 | 3.90% | 10.4 | 184 |
| random | 10 | -152.002 +- 5.034 | -213.392 +- 180.730 | 3.29% | 8.5 | 184 |
| random_size_cap | 10 | -152.002 +- 5.034 | -151.964 +- 4.654 | 2.58% | 7.0 | 146 |
| v1_robust_gate_am_rule | 10 | -152.002 +- 5.034 | -152.937 +- 6.177 | 0.00% | 4.0 | 256 |
| v1_robust_gate | 10 | -152.002 +- 5.034 | -152.938 +- 6.178 | 0.00% | 3.8 | 246 |

![gym/Pendulum-v1/{'g': 10.0}/seeds+2000000](gym_Pendulum_v1___g___10_0__seeds_2000000.png)

## gym/Pendulum-v1/{'g': 13.0}/seeds+2000000

| run | n runs | return start | return end | weights changed | edits kept | rollout sets used |
|---|---|---|---|---|---|---|
| fit_pinned | 10 | -174.293 +- 5.773 | -177.185 +- 6.804 | 0.00% | 1.5 | 80 |
| fit | 10 | -174.293 +- 5.773 | -177.201 +- 6.687 | 0.00% | 1.5 | 80 |
| random_am_rule | 10 | -174.293 +- 5.773 | -232.867 +- 175.503 | 3.90% | 10.4 | 184 |
| random | 10 | -174.293 +- 5.773 | -233.148 +- 176.994 | 3.29% | 8.5 | 184 |
| random_size_cap | 10 | -174.293 +- 5.773 | -174.159 +- 5.146 | 2.58% | 7.0 | 146 |
| v1_robust_gate_am_rule | 10 | -174.293 +- 5.773 | -173.720 +- 5.095 | 0.00% | 4.0 | 256 |
| v1_robust_gate | 10 | -174.293 +- 5.773 | -173.719 +- 5.096 | 0.00% | 3.8 | 246 |

![gym/Pendulum-v1/{'g': 13.0}/seeds+2000000](gym_Pendulum_v1___g___13_0__seeds_2000000.png)

## gym/Pendulum-v1/{'g': 14.0}/seeds+2000000

| run | n runs | return start | return end | weights changed | edits kept | rollout sets used |
|---|---|---|---|---|---|---|
| fit_pinned | 10 | -963.639 +- 18.842 | -191.930 +- 9.987 | 0.00% | 1.5 | 80 |
| fit | 10 | -963.639 +- 18.842 | -192.103 +- 9.825 | 0.00% | 1.5 | 80 |
| random_am_rule | 10 | -963.639 +- 18.842 | -741.896 +- 218.321 | 3.90% | 10.4 | 184 |
| random | 10 | -963.639 +- 18.842 | -747.212 +- 220.484 | 3.29% | 8.5 | 184 |
| random_size_cap | 10 | -963.639 +- 18.842 | -952.809 +- 20.707 | 2.58% | 7.0 | 146 |
| v1_robust_gate_am_rule | 10 | -963.639 +- 18.842 | -183.951 +- 8.373 | 0.00% | 4.0 | 256 |
| v1_robust_gate | 10 | -963.639 +- 18.842 | -183.945 +- 8.374 | 0.00% | 3.8 | 246 |

![gym/Pendulum-v1/{'g': 14.0}/seeds+2000000](gym_Pendulum_v1___g___14_0__seeds_2000000.png)

# Every claim, per run

## fit_pinned (results/agentmimic_ideas_pendulum/fit_pinned_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_pinned_units:seed=0 | fit_pinned_units | -1037.202 | -204.107 | +833.0942 | 59.3789 | yes |  |
| scale_output:k=1.5 | scale_output | -204.107 | -198.843 | +5.2647 | 8.2176 | no | gain not larger than noise |

## fit_pinned (results/agentmimic_ideas_pendulum/fit_pinned_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_pinned_units:seed=1 | fit_pinned_units | -934.726 | -182.023 | +752.7031 | 69.5390 | yes |  |
| scale_output:k=1.5 | scale_output | -182.023 | -167.171 | +14.8512 | 16.2659 | no | gain not larger than noise |

## fit_pinned (results/agentmimic_ideas_pendulum/fit_pinned_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_pinned_units:seed=2 | fit_pinned_units | -935.193 | -214.625 | +720.5686 | 86.8779 | yes |  |
| scale_output:k=1.5 | scale_output | -214.625 | -193.676 | +20.9490 | 17.3570 | yes |  |

## fit_pinned (results/agentmimic_ideas_pendulum/fit_pinned_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_pinned_units:seed=3 | fit_pinned_units | -931.121 | -189.319 | +741.8023 | 72.6802 | yes |  |
| scale_output:k=2.0 | scale_output | -189.319 | -162.219 | +27.0999 | 11.3249 | yes |  |

## fit_pinned (results/agentmimic_ideas_pendulum/fit_pinned_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_pinned_units:seed=4 | fit_pinned_units | -956.298 | -201.901 | +754.3976 | 70.6653 | yes |  |
| scale_output:k=1.5 | scale_output | -201.901 | -190.245 | +11.6553 | 13.2407 | no | gain not larger than noise |

## fit_pinned (results/agentmimic_ideas_pendulum/fit_pinned_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_pinned_units:seed=5 | fit_pinned_units | -1009.109 | -263.656 | +745.4532 | 60.6124 | yes |  |
| scale_output:k=1.5 | scale_output | -263.656 | -179.255 | +84.4006 | 28.5400 | yes |  |

## fit_pinned (results/agentmimic_ideas_pendulum/fit_pinned_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_pinned_units:seed=6 | fit_pinned_units | -1016.682 | -220.689 | +795.9935 | 72.5104 | yes |  |
| scale_output:k=1.5 | scale_output | -220.689 | -205.423 | +15.2654 | 12.9590 | yes |  |

## fit_pinned (results/agentmimic_ideas_pendulum/fit_pinned_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_pinned_units:seed=7 | fit_pinned_units | -959.194 | -210.595 | +748.5985 | 92.6340 | yes |  |
| scale_output:k=1.2 | scale_output | -210.595 | -199.487 | +11.1086 | 9.3118 | yes |  |

## fit_pinned (results/agentmimic_ideas_pendulum/fit_pinned_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_pinned_units:seed=8 | fit_pinned_units | -1013.101 | -205.543 | +807.5582 | 62.5579 | yes |  |
| scale_output:k=1.5 | scale_output | -205.543 | -196.980 | +8.5633 | 9.1475 | no | gain not larger than noise |

## fit_pinned (results/agentmimic_ideas_pendulum/fit_pinned_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_pinned_units:seed=9 | fit_pinned_units | -955.000 | -180.440 | +774.5601 | 71.1114 | yes |  |
| scale_output:k=1.5 | scale_output | -180.440 | -175.215 | +5.2251 | 8.4192 | no | gain not larger than noise |

## fit (results/agentmimic_ideas_pendulum/fit_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=0 | fit_residual_units | -1037.202 | -204.130 | +833.0712 | 59.3598 | yes |  |
| scale_output:k=1.5 | scale_output | -204.130 | -198.865 | +5.2656 | 8.2089 | no | gain not larger than noise |

## fit (results/agentmimic_ideas_pendulum/fit_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=1 | fit_residual_units | -934.726 | -182.023 | +752.7029 | 69.5425 | yes |  |
| scale_output:k=1.5 | scale_output | -182.023 | -167.175 | +14.8481 | 16.2619 | no | gain not larger than noise |

## fit (results/agentmimic_ideas_pendulum/fit_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=2 | fit_residual_units | -935.193 | -214.652 | +720.5411 | 86.8354 | yes |  |
| scale_output:k=1.5 | scale_output | -214.652 | -193.689 | +20.9634 | 17.3267 | yes |  |

## fit (results/agentmimic_ideas_pendulum/fit_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=3 | fit_residual_units | -931.121 | -187.109 | +744.0126 | 70.5344 | yes |  |
| scale_output:k=2.0 | scale_output | -187.109 | -162.821 | +24.2884 | 9.2983 | yes |  |

## fit (results/agentmimic_ideas_pendulum/fit_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=4 | fit_residual_units | -956.298 | -202.037 | +754.2618 | 70.6770 | yes |  |
| scale_output:k=1.5 | scale_output | -202.037 | -190.252 | +11.7844 | 13.1947 | no | gain not larger than noise |

## fit (results/agentmimic_ideas_pendulum/fit_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=5 | fit_residual_units | -1009.109 | -263.626 | +745.4824 | 60.5962 | yes |  |
| scale_output:k=1.5 | scale_output | -263.626 | -172.958 | +90.6686 | 28.4406 | yes |  |

## fit (results/agentmimic_ideas_pendulum/fit_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=6 | fit_residual_units | -1016.682 | -220.662 | +796.0204 | 72.4584 | yes |  |
| scale_output:k=1.5 | scale_output | -220.662 | -205.427 | +15.2347 | 13.0006 | yes |  |

## fit (results/agentmimic_ideas_pendulum/fit_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=7 | fit_residual_units | -959.194 | -207.567 | +751.6269 | 94.0481 | yes |  |
| scale_output:k=1.2 | scale_output | -207.567 | -196.351 | +11.2164 | 9.3101 | yes |  |

## fit (results/agentmimic_ideas_pendulum/fit_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=8 | fit_residual_units | -1013.101 | -205.569 | +807.5325 | 62.5397 | yes |  |
| scale_output:k=1.5 | scale_output | -205.569 | -196.972 | +8.5967 | 9.0994 | no | gain not larger than noise |

## fit (results/agentmimic_ideas_pendulum/fit_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| fit_residual_units:seed=9 | fit_residual_units | -955.000 | -180.630 | +774.3696 | 71.1167 | yes |  |
| scale_output:k=1.5 | scale_output | -180.630 | -175.344 | +5.2858 | 8.3972 | no | gain not larger than noise |

## random_am_rule (results/agentmimic_ideas_pendulum/random_am_rule_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1037.202 | -1140.013 | -102.8117 | 49.4620 | no | not better |
| rand1 | scale_param | -1037.202 | -1036.071 | +1.1307 | 0.3461 | yes |  |
| rand2 | scale_param | -1036.071 | -1039.017 | -2.9458 | 0.6375 | no | not better |
| rand3 | scale_param | -1036.071 | -1006.537 | +29.5339 | 6.7701 | yes |  |
| rand4 | scale_param | -1006.537 | -994.817 | +11.7204 | 3.9210 | yes |  |
| rand5 | scale_param | -994.817 | -995.117 | -0.3009 | 0.1215 | no | not better |
| rand6 | scale_param | -994.817 | -1010.160 | -15.3433 | 4.5093 | no | not better |
| rand7 | scale_param | -994.817 | -994.840 | -0.0235 | 0.0156 | no | not better |
| rand8 | scale_param | -994.817 | -994.555 | +0.2619 | 0.1000 | yes |  |
| rand9 | scale_param | -994.555 | -994.758 | -0.2036 | 0.0776 | no | not better |
| rand10 | scale_param | -994.555 | -994.322 | +0.2332 | 0.0989 | yes |  |
| rand11 | scale_param | -994.322 | -994.314 | +0.0080 | 0.0037 | yes |  |
| rand12 | scale_param | -994.314 | -994.348 | -0.0346 | 0.0288 | no | not better |
| rand13 | scale_param | -994.314 | -993.345 | +0.9681 | 0.2965 | yes |  |
| rand14 | scale_param | -993.345 | -993.584 | -0.2384 | 0.0635 | no | not better |
| rand15 | scale_param | -993.345 | -993.277 | +0.0687 | 0.0223 | yes |  |
| rand16 | scale_param | -993.277 | -993.350 | -0.0730 | 0.0227 | no | not better |
| rand17 | scale_param | -993.277 | -1027.270 | -33.9927 | 9.9083 | no | not better |
| rand18 | scale_param | -993.277 | -993.098 | +0.1790 | 0.0544 | yes |  |
| rand19 | scale_param | -993.098 | -993.140 | -0.0420 | 0.0142 | no | not better |

## random_am_rule (results/agentmimic_ideas_pendulum/random_am_rule_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -934.726 | -934.271 | +0.4546 | 0.1147 | yes |  |
| rand1 | scale_param | -934.271 | -635.669 | +298.6023 | 67.0830 | yes |  |
| rand2 | scale_param | -635.669 | -648.951 | -13.2820 | 5.8234 | no | not better |
| rand3 | scale_param | -635.669 | -622.982 | +12.6869 | 3.2623 | yes |  |
| rand4 | scale_param | -622.982 | -615.165 | +7.8166 | 7.4200 | yes |  |
| rand5 | scale_param | -615.165 | -642.253 | -27.0875 | 16.8167 | no | not better |
| rand6 | scale_param | -615.165 | -618.106 | -2.9410 | 6.6315 | no | not better |
| rand7 | scale_param | -615.165 | -621.275 | -6.1097 | 7.1637 | no | not better |
| rand8 | scale_param | -615.165 | -865.235 | -250.0698 | 14.3661 | no | not better |
| rand9 | scale_param | -615.165 | -614.693 | +0.4724 | 0.5706 | yes |  |
| rand10 | scale_param | -614.693 | -612.489 | +2.2035 | 1.1403 | yes |  |
| rand11 | scale_param | -612.489 | -608.393 | +4.0957 | 2.6610 | yes |  |
| rand12 | scale_param | -608.393 | -610.004 | -1.6102 | 1.4645 | no | not better |
| rand13 | scale_param | -608.393 | -608.187 | +0.2067 | 0.2052 | yes |  |
| rand14 | scale_param | -608.187 | -1126.889 | -518.7018 | 14.6614 | no | not better |
| rand15 | scale_param | -608.187 | -610.260 | -2.0735 | 1.4927 | no | not better |
| rand16 | scale_param | -608.187 | -609.997 | -1.8104 | 1.5289 | no | not better |
| rand17 | scale_param | -608.187 | -607.124 | +1.0626 | 0.5933 | yes |  |
| rand18 | scale_param | -607.124 | -607.037 | +0.0873 | 0.1514 | yes |  |
| rand19 | scale_param | -607.037 | -623.305 | -16.2686 | 7.0240 | no | not better |

## random_am_rule (results/agentmimic_ideas_pendulum/random_am_rule_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -935.193 | -993.506 | -58.3128 | 11.0748 | no | not better |
| rand1 | scale_param | -935.193 | -938.476 | -3.2828 | 1.6499 | no | not better |
| rand2 | scale_param | -935.193 | -935.606 | -0.4127 | 0.1644 | no | not better |
| rand3 | scale_param | -935.193 | -934.854 | +0.3391 | 0.1013 | yes |  |
| rand4 | scale_param | -934.854 | -1003.212 | -68.3579 | 9.4129 | no | not better |
| rand5 | scale_param | -934.854 | -931.514 | +3.3400 | 1.1213 | yes |  |
| rand6 | scale_param | -931.514 | -930.123 | +1.3907 | 0.7376 | yes |  |
| rand7 | scale_param | -930.123 | -929.891 | +0.2320 | 0.1090 | yes |  |
| rand8 | scale_param | -929.891 | -929.890 | +0.0013 | 0.0013 | yes |  |
| rand9 | scale_param | -929.890 | -894.980 | +34.9104 | 13.3059 | yes |  |
| rand10 | scale_param | -894.980 | -894.646 | +0.3335 | 0.1623 | yes |  |
| rand11 | scale_param | -894.646 | -894.655 | -0.0093 | 0.0033 | no | not better |
| rand12 | scale_param | -894.646 | -894.797 | -0.1511 | 0.0444 | no | not better |
| rand13 | scale_param | -894.646 | -937.260 | -42.6137 | 16.4521 | no | not better |
| rand14 | scale_param | -894.646 | -899.328 | -4.6814 | 0.8847 | no | not better |
| rand15 | scale_param | -894.646 | -868.596 | +26.0501 | 9.6823 | yes |  |
| rand16 | scale_param | -868.596 | -868.389 | +0.2074 | 0.2487 | yes |  |
| rand17 | scale_param | -868.389 | -870.044 | -1.6557 | 1.4467 | no | not better |
| rand18 | scale_param | -868.389 | -847.342 | +21.0470 | 5.2463 | yes |  |
| rand19 | scale_param | -847.342 | -847.327 | +0.0149 | 0.0164 | yes |  |

## random_am_rule (results/agentmimic_ideas_pendulum/random_am_rule_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -931.121 | -930.795 | +0.3260 | 0.0792 | yes |  |
| rand1 | scale_param | -930.795 | -924.249 | +6.5463 | 45.3506 | yes |  |
| rand2 | scale_param | -924.249 | -924.246 | +0.0035 | 0.2164 | yes |  |
| rand3 | scale_param | -924.246 | -924.335 | -0.0895 | 0.0223 | no | not better |
| rand4 | scale_param | -924.246 | -922.032 | +2.2140 | 0.5598 | yes |  |
| rand5 | scale_param | -922.032 | -921.945 | +0.0861 | 0.0222 | yes |  |
| rand6 | scale_param | -921.945 | -922.701 | -0.7552 | 0.1889 | no | not better |
| rand7 | scale_param | -921.945 | -921.706 | +0.2393 | 0.0735 | yes |  |
| rand8 | scale_param | -921.706 | -1077.659 | -155.9527 | 47.4716 | no | not better |
| rand9 | scale_param | -921.706 | -915.287 | +6.4195 | 2.0363 | yes |  |
| rand10 | scale_param | -915.287 | -1180.439 | -265.1527 | 66.9356 | no | not better |
| rand11 | scale_param | -915.287 | -915.824 | -0.5372 | 0.2840 | no | not better |
| rand12 | scale_param | -915.287 | -905.077 | +10.2100 | 2.7600 | yes |  |
| rand13 | scale_param | -905.077 | -885.010 | +20.0665 | 5.0501 | yes |  |
| rand14 | scale_param | -885.010 | -884.812 | +0.1979 | 0.8865 | yes |  |
| rand15 | scale_param | -884.812 | -884.894 | -0.0816 | 0.0952 | no | not better |
| rand16 | scale_param | -884.812 | -884.109 | +0.7035 | 0.7629 | yes |  |
| rand17 | scale_param | -884.109 | -882.835 | +1.2738 | 0.3771 | yes |  |
| rand18 | scale_param | -882.835 | -840.295 | +42.5396 | 42.8063 | yes |  |
| rand19 | scale_param | -840.295 | -836.383 | +3.9123 | 39.4739 | yes |  |

## random_am_rule (results/agentmimic_ideas_pendulum/random_am_rule_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -956.298 | -956.313 | -0.0146 | 0.0030 | no | not better |
| rand1 | scale_param | -956.298 | -892.247 | +64.0514 | 4.8334 | yes |  |
| rand2 | scale_param | -892.247 | -882.273 | +9.9744 | 4.4029 | yes |  |
| rand3 | scale_param | -882.273 | -882.279 | -0.0070 | 0.0074 | no | not better |
| rand4 | scale_param | -882.273 | -881.967 | +0.3051 | 0.1357 | yes |  |
| rand5 | scale_param | -881.967 | -881.989 | -0.0216 | 0.0118 | no | not better |
| rand6 | scale_param | -881.967 | -818.699 | +63.2682 | 11.4614 | yes |  |
| rand7 | scale_param | -818.699 | -818.109 | +0.5903 | 1.8904 | yes |  |
| rand8 | scale_param | -818.109 | -803.398 | +14.7105 | 5.9354 | yes |  |
| rand9 | scale_param | -803.398 | -661.723 | +141.6758 | 86.0562 | yes |  |
| rand10 | scale_param | -661.723 | -636.058 | +25.6648 | 86.4204 | yes |  |
| rand11 | scale_param | -636.058 | -660.196 | -24.1379 | 66.5305 | no | not better |
| rand12 | scale_param | -636.058 | -679.677 | -43.6191 | 37.0538 | no | not better |
| rand13 | scale_param | -636.058 | -233.248 | +402.8099 | 55.6837 | yes |  |
| rand14 | scale_param | -233.248 | -233.249 | -0.0015 | 0.0122 | no | not better |
| rand15 | scale_param | -233.248 | -245.510 | -12.2621 | 16.3146 | no | not better |
| rand16 | scale_param | -233.248 | -233.195 | +0.0533 | 0.0395 | yes |  |
| rand17 | scale_param | -233.195 | -233.165 | +0.0295 | 0.0756 | yes |  |
| rand18 | scale_param | -233.165 | -233.192 | -0.0267 | 0.0639 | no | not better |
| rand19 | scale_param | -233.165 | -233.173 | -0.0076 | 0.0357 | no | not better |

## random_am_rule (results/agentmimic_ideas_pendulum/random_am_rule_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1009.109 | -1009.596 | -0.4872 | 0.1142 | no | not better |
| rand1 | scale_param | -1009.109 | -1009.133 | -0.0242 | 0.0061 | no | not better |
| rand2 | scale_param | -1009.109 | -1013.513 | -4.4043 | 1.2419 | no | not better |
| rand3 | scale_param | -1009.109 | -1008.880 | +0.2286 | 0.0900 | yes |  |
| rand4 | scale_param | -1008.880 | -1010.449 | -1.5690 | 0.6975 | no | not better |
| rand5 | scale_param | -1008.880 | -1008.929 | -0.0483 | 0.0134 | no | not better |
| rand6 | scale_param | -1008.880 | -1008.773 | +0.1074 | 0.0311 | yes |  |
| rand7 | scale_param | -1008.773 | -1008.220 | +0.5525 | 0.1412 | yes |  |
| rand8 | scale_param | -1008.220 | -940.718 | +67.5024 | 7.7601 | yes |  |
| rand9 | scale_param | -940.718 | -940.723 | -0.0056 | 0.0028 | no | not better |
| rand10 | scale_param | -940.718 | -940.747 | -0.0294 | 0.0322 | no | not better |
| rand11 | scale_param | -940.718 | -999.435 | -58.7175 | 8.7808 | no | not better |
| rand12 | scale_param | -940.718 | -940.864 | -0.1456 | 0.0939 | no | not better |
| rand13 | scale_param | -940.718 | -940.927 | -0.2087 | 0.0961 | no | not better |
| rand14 | scale_param | -940.718 | -1013.937 | -73.2196 | 7.0369 | no | not better |
| rand15 | scale_param | -940.718 | -942.917 | -2.1991 | 1.2119 | no | not better |
| rand16 | scale_param | -940.718 | -945.248 | -4.5305 | 2.5015 | no | not better |
| rand17 | scale_param | -940.718 | -940.721 | -0.0030 | 0.0014 | no | not better |
| rand18 | scale_param | -940.718 | -940.726 | -0.0082 | 0.0072 | no | not better |
| rand19 | scale_param | -940.718 | -933.595 | +7.1233 | 5.2372 | yes |  |

## random_am_rule (results/agentmimic_ideas_pendulum/random_am_rule_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1016.682 | -1016.675 | +0.0073 | 0.0096 | yes |  |
| rand1 | scale_param | -1016.675 | -1045.514 | -28.8385 | 6.5910 | no | not better |
| rand2 | scale_param | -1016.675 | -1016.672 | +0.0035 | 0.0028 | yes |  |
| rand3 | scale_param | -1016.672 | -1016.434 | +0.2377 | 0.1143 | yes |  |
| rand4 | scale_param | -1016.434 | -1018.901 | -2.4667 | 0.8956 | no | not better |
| rand5 | scale_param | -1016.434 | -1016.189 | +0.2451 | 0.0930 | yes |  |
| rand6 | scale_param | -1016.189 | -1183.940 | -167.7513 | 47.0745 | no | not better |
| rand7 | scale_param | -1016.189 | -957.179 | +59.0095 | 9.8435 | yes |  |
| rand8 | scale_param | -957.179 | -929.157 | +28.0224 | 7.9933 | yes |  |
| rand9 | scale_param | -929.157 | -934.333 | -5.1761 | 1.7730 | no | not better |
| rand10 | scale_param | -929.157 | -929.147 | +0.0102 | 0.0539 | yes |  |
| rand11 | scale_param | -929.147 | -929.195 | -0.0483 | 0.0333 | no | not better |
| rand12 | scale_param | -929.147 | -929.148 | -0.0014 | 0.0007 | no | not better |
| rand13 | scale_param | -929.147 | -929.278 | -0.1316 | 0.0556 | no | not better |
| rand14 | scale_param | -929.147 | -928.918 | +0.2289 | 0.2595 | yes |  |
| rand15 | scale_param | -928.918 | -990.688 | -61.7705 | 9.6473 | no | not better |
| rand16 | scale_param | -928.918 | -914.417 | +14.5004 | 5.7572 | yes |  |
| rand17 | scale_param | -914.417 | -914.417 | +0.0002 | 0.0037 | yes |  |
| rand18 | scale_param | -914.417 | -907.434 | +6.9828 | 1.9195 | yes |  |
| rand19 | scale_param | -907.434 | -907.191 | +0.2436 | 0.5464 | yes |  |

## random_am_rule (results/agentmimic_ideas_pendulum/random_am_rule_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -959.194 | -892.558 | +66.6357 | 10.8446 | yes |  |
| rand1 | scale_param | -892.558 | -889.352 | +3.2063 | 1.7945 | yes |  |
| rand2 | scale_param | -889.352 | -881.062 | +8.2902 | 4.5691 | yes |  |
| rand3 | scale_param | -881.062 | -1140.138 | -259.0765 | 83.6673 | no | not better |
| rand4 | scale_param | -881.062 | -881.052 | +0.0095 | 0.0062 | yes |  |
| rand5 | scale_param | -881.052 | -883.709 | -2.6569 | 1.6364 | no | not better |
| rand6 | scale_param | -881.052 | -881.057 | -0.0045 | 0.0049 | no | not better |
| rand7 | scale_param | -881.052 | -880.656 | +0.3966 | 0.1214 | yes |  |
| rand8 | scale_param | -880.656 | -880.613 | +0.0423 | 0.0250 | yes |  |
| rand9 | scale_param | -880.613 | -813.496 | +67.1171 | 10.6989 | yes |  |
| rand10 | scale_param | -813.496 | -813.699 | -0.2024 | 0.9973 | no | not better |
| rand11 | scale_param | -813.496 | -813.895 | -0.3993 | 0.9598 | no | not better |
| rand12 | scale_param | -813.496 | -813.735 | -0.2384 | 0.6976 | no | not better |
| rand13 | scale_param | -813.496 | -896.793 | -83.2968 | 8.6292 | no | not better |
| rand14 | scale_param | -813.496 | -813.074 | +0.4220 | 0.8429 | yes |  |
| rand15 | scale_param | -813.074 | -777.078 | +35.9959 | 10.9185 | yes |  |
| rand16 | scale_param | -777.078 | -776.215 | +0.8628 | 1.5351 | yes |  |
| rand17 | scale_param | -776.215 | -781.971 | -5.7551 | 3.6457 | no | not better |
| rand18 | scale_param | -776.215 | -591.235 | +184.9809 | 52.2880 | yes |  |
| rand19 | scale_param | -591.235 | -797.891 | -206.6564 | 53.8875 | no | not better |

## random_am_rule (results/agentmimic_ideas_pendulum/random_am_rule_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1013.101 | -1013.580 | -0.4790 | 0.1602 | no | not better |
| rand1 | scale_param | -1013.101 | -1017.332 | -4.2302 | 0.9513 | no | not better |
| rand2 | scale_param | -1013.101 | -1013.446 | -0.3449 | 0.1271 | no | not better |
| rand3 | scale_param | -1013.101 | -1013.222 | -0.1203 | 0.0529 | no | not better |
| rand4 | scale_param | -1013.101 | -1013.488 | -0.3867 | 0.2482 | no | not better |
| rand5 | scale_param | -1013.101 | -1011.544 | +1.5573 | 0.3909 | yes |  |
| rand6 | scale_param | -1011.544 | -1141.904 | -130.3601 | 49.9897 | no | not better |
| rand7 | scale_param | -1011.544 | -1008.331 | +3.2130 | 0.5814 | yes |  |
| rand8 | scale_param | -1008.331 | -1008.277 | +0.0545 | 0.0124 | yes |  |
| rand9 | scale_param | -1008.277 | -1004.196 | +4.0808 | 0.8061 | yes |  |
| rand10 | scale_param | -1004.196 | -1004.197 | -0.0009 | 0.0003 | no | not better |
| rand11 | scale_param | -1004.196 | -1003.945 | +0.2511 | 0.0634 | yes |  |
| rand12 | scale_param | -1003.945 | -1003.816 | +0.1290 | 0.0402 | yes |  |
| rand13 | scale_param | -1003.816 | -1003.805 | +0.0108 | 0.0040 | yes |  |
| rand14 | scale_param | -1003.805 | -1003.822 | -0.0174 | 0.0157 | no | not better |
| rand15 | scale_param | -1003.805 | -1003.796 | +0.0087 | 0.0037 | yes |  |
| rand16 | scale_param | -1003.796 | -1003.987 | -0.1910 | 0.0526 | no | not better |
| rand17 | scale_param | -1003.796 | -1001.706 | +2.0905 | 0.4152 | yes |  |
| rand18 | scale_param | -1001.706 | -1016.735 | -15.0296 | 2.3693 | no | not better |
| rand19 | scale_param | -1001.706 | -1001.691 | +0.0143 | 0.0037 | yes |  |

## random_am_rule (results/agentmimic_ideas_pendulum/random_am_rule_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -955.000 | -956.415 | -1.4148 | 0.4020 | no | not better |
| rand1 | scale_param | -955.000 | -948.306 | +6.6939 | 2.6085 | yes |  |
| rand2 | scale_param | -948.306 | -949.016 | -0.7103 | 0.2594 | no | not better |
| rand3 | scale_param | -948.306 | -889.831 | +58.4747 | 11.1893 | yes |  |
| rand4 | scale_param | -889.831 | -1059.668 | -169.8373 | 56.9684 | no | not better |
| rand5 | scale_param | -889.831 | -889.828 | +0.0031 | 0.0027 | yes |  |
| rand6 | scale_param | -889.828 | -889.830 | -0.0022 | 0.0077 | no | not better |
| rand7 | scale_param | -889.828 | -888.527 | +1.3006 | 0.6214 | yes |  |
| rand8 | scale_param | -888.527 | -833.018 | +55.5093 | 16.1623 | yes |  |
| rand9 | scale_param | -833.018 | -794.019 | +38.9996 | 10.3152 | yes |  |
| rand10 | scale_param | -794.019 | -794.588 | -0.5692 | 1.0130 | no | not better |
| rand11 | scale_param | -794.019 | -793.985 | +0.0335 | 0.8997 | yes |  |
| rand12 | scale_param | -793.985 | -796.180 | -2.1951 | 2.6059 | no | not better |
| rand13 | scale_param | -793.985 | -793.677 | +0.3079 | 0.5210 | yes |  |
| rand14 | scale_param | -793.677 | -681.202 | +112.4756 | 28.2982 | yes |  |
| rand15 | scale_param | -681.202 | -580.445 | +100.7562 | 63.1711 | yes |  |
| rand16 | scale_param | -580.445 | -559.144 | +21.3011 | 66.3599 | yes |  |
| rand17 | scale_param | -559.144 | -611.616 | -52.4720 | 86.0518 | no | not better |
| rand18 | scale_param | -559.144 | -559.185 | -0.0406 | 72.8250 | no | not better |
| rand19 | scale_param | -559.144 | -876.426 | -317.2821 | 40.6085 | no | not better |

## random (results/agentmimic_ideas_pendulum/random_run0/)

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

## random (results/agentmimic_ideas_pendulum/random_run1/)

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

## random (results/agentmimic_ideas_pendulum/random_run2/)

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

## random (results/agentmimic_ideas_pendulum/random_run3/)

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

## random (results/agentmimic_ideas_pendulum/random_run4/)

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

## random (results/agentmimic_ideas_pendulum/random_run5/)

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

## random (results/agentmimic_ideas_pendulum/random_run6/)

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

## random (results/agentmimic_ideas_pendulum/random_run7/)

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

## random (results/agentmimic_ideas_pendulum/random_run8/)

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

## random (results/agentmimic_ideas_pendulum/random_run9/)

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

## random_size_cap (results/agentmimic_ideas_pendulum/random_size_cap_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | | | | | no |  |
| rand1 | scale_param | -1037.202 | -1036.071 | +1.1307 | 0.3461 | yes |  |
| rand2 | scale_param | -1036.071 | -1039.017 | -2.9458 | 0.6375 | no | got worse |
| rand3 | scale_param | | | | | no |  |
| rand4 | scale_param | -1036.071 | -1024.493 | +11.5783 | 1.8329 | yes |  |
| rand5 | scale_param | -1024.493 | -1024.868 | -0.3749 | 0.1194 | no | got worse |
| rand6 | scale_param | -1024.493 | -1035.361 | -10.8684 | 1.9134 | no | got worse |
| rand7 | scale_param | -1024.493 | -1024.535 | -0.0424 | 0.0131 | no | got worse |
| rand8 | scale_param | -1024.493 | -1024.192 | +0.3001 | 0.0828 | yes |  |
| rand9 | scale_param | -1024.192 | -1024.418 | -0.2259 | 0.0635 | no | got worse |
| rand10 | scale_param | -1024.192 | -1023.754 | +0.4382 | 0.0878 | yes |  |
| rand11 | scale_param | -1023.754 | -1023.744 | +0.0105 | 0.0025 | yes |  |
| rand12 | scale_param | -1023.744 | -1023.709 | +0.0349 | 0.0249 | yes |  |
| rand13 | scale_param | -1023.709 | -1022.397 | +1.3113 | 0.3083 | yes |  |
| rand14 | scale_param | -1022.397 | -1022.720 | -0.3226 | 0.0782 | no | got worse |
| rand15 | scale_param | -1022.397 | -1022.329 | +0.0681 | 0.0274 | yes |  |
| rand16 | scale_param | -1022.329 | -1022.422 | -0.0921 | 0.0324 | no | got worse |
| rand17 | scale_param | | | | | no |  |
| rand18 | scale_param | -1022.329 | -1022.105 | +0.2246 | 0.0727 | yes |  |
| rand19 | scale_param | -1022.105 | -1022.165 | -0.0606 | 0.0163 | no | got worse |

## random_size_cap (results/agentmimic_ideas_pendulum/random_size_cap_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -934.726 | -934.271 | +0.4546 | 0.1147 | yes |  |
| rand1 | scale_param | | | | | no |  |
| rand2 | scale_param | -934.271 | -933.483 | +0.7884 | 0.3029 | yes |  |
| rand3 | scale_param | -933.483 | -934.560 | -1.0772 | 0.3890 | no | got worse |
| rand4 | scale_param | -933.483 | -937.976 | -4.4937 | 0.9629 | no | got worse |
| rand5 | scale_param | -933.483 | -923.555 | +9.9271 | 2.7335 | yes |  |
| rand6 | scale_param | -923.555 | -923.352 | +0.2039 | 0.0733 | yes |  |
| rand7 | scale_param | -923.352 | -922.844 | +0.5072 | 0.1647 | yes |  |
| rand8 | scale_param | | | | | no |  |
| rand9 | scale_param | -922.844 | -922.536 | +0.3089 | 0.0982 | yes |  |
| rand10 | scale_param | -922.536 | -921.512 | +1.0232 | 0.2929 | yes |  |
| rand11 | scale_param | -921.512 | -922.413 | -0.9005 | 0.2487 | no | got worse |
| rand12 | scale_param | -921.512 | -921.204 | +0.3087 | 0.1083 | yes |  |
| rand13 | scale_param | -921.204 | -921.230 | -0.0268 | 0.0092 | no | got worse |
| rand14 | scale_param | | | | | no |  |
| rand15 | scale_param | -921.204 | -921.164 | +0.0398 | 0.0397 | yes |  |
| rand16 | scale_param | -921.164 | -919.789 | +1.3746 | 0.4215 | yes |  |
| rand17 | scale_param | -919.789 | -921.938 | -2.1490 | 0.6193 | no | got worse |
| rand18 | scale_param | -919.789 | -920.845 | -1.0558 | 0.3366 | no | got worse |
| rand19 | scale_param | -919.789 | -916.718 | +3.0715 | 0.7916 | yes |  |

## random_size_cap (results/agentmimic_ideas_pendulum/random_size_cap_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | | | | | no |  |
| rand1 | scale_param | -935.193 | -938.476 | -3.2828 | 1.6499 | no | got worse |
| rand2 | scale_param | -935.193 | -935.606 | -0.4127 | 0.1644 | no | got worse |
| rand3 | scale_param | -935.193 | -934.854 | +0.3391 | 0.1013 | yes |  |
| rand4 | scale_param | | | | | no |  |
| rand5 | scale_param | -934.854 | -931.514 | +3.3400 | 1.1213 | yes |  |
| rand6 | scale_param | -931.514 | -930.123 | +1.3907 | 0.7376 | yes |  |
| rand7 | scale_param | -930.123 | -929.891 | +0.2320 | 0.1090 | yes |  |
| rand8 | scale_param | -929.891 | -929.890 | +0.0013 | 0.0013 | no | gain not larger than noise |
| rand9 | scale_param | | | | | no |  |
| rand10 | scale_param | -929.891 | -929.732 | +0.1590 | 0.0969 | yes |  |
| rand11 | scale_param | -929.732 | -929.769 | -0.0362 | 0.0223 | no | got worse |
| rand12 | scale_param | -929.732 | -929.919 | -0.1869 | 0.0786 | no | got worse |
| rand13 | scale_param | | | | | no |  |
| rand14 | scale_param | -929.732 | -936.376 | -6.6432 | 2.9738 | no | got worse |
| rand15 | scale_param | | | | | no |  |
| rand16 | scale_param | -929.732 | -929.511 | +0.2211 | 0.0889 | yes |  |
| rand17 | scale_param | -929.511 | -931.611 | -2.0998 | 1.0700 | no | got worse |
| rand18 | scale_param | | | | | no |  |
| rand19 | scale_param | -929.511 | -929.501 | +0.0098 | 0.0046 | yes |  |

## random_size_cap (results/agentmimic_ideas_pendulum/random_size_cap_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -931.121 | -930.795 | +0.3260 | 0.0792 | yes |  |
| rand1 | scale_param | | | | | no |  |
| rand2 | scale_param | -930.795 | -931.167 | -0.3713 | 0.2164 | no | got worse |
| rand3 | scale_param | -930.795 | -930.880 | -0.0845 | 0.0224 | no | got worse |
| rand4 | scale_param | -930.795 | -928.588 | +2.2070 | 0.7633 | yes |  |
| rand5 | scale_param | -928.588 | -928.536 | +0.0528 | 0.0176 | yes |  |
| rand6 | scale_param | -928.536 | -928.976 | -0.4402 | 0.1546 | no | got worse |
| rand7 | scale_param | -928.536 | -928.102 | +0.4337 | 0.1542 | yes |  |
| rand8 | scale_param | | | | | no |  |
| rand9 | scale_param | -928.102 | -924.792 | +3.3098 | 0.9436 | yes |  |
| rand10 | scale_param | | | | | no |  |
| rand11 | scale_param | -924.792 | -925.377 | -0.5853 | 0.1918 | no | got worse |
| rand12 | scale_param | -924.792 | -908.632 | +16.1605 | 3.5264 | yes |  |
| rand13 | scale_param | | | | | no |  |
| rand14 | scale_param | -908.632 | -907.464 | +1.1681 | 0.4294 | yes |  |
| rand15 | scale_param | -907.464 | -907.565 | -0.1011 | 0.0321 | no | got worse |
| rand16 | scale_param | -907.464 | -904.003 | +3.4608 | 1.1497 | yes |  |
| rand17 | scale_param | -904.003 | -900.623 | +3.3792 | 0.9072 | yes |  |
| rand18 | scale_param | | | | | no |  |
| rand19 | scale_param | -900.623 | -912.465 | -11.8415 | 41.9564 | no | got worse |

## random_size_cap (results/agentmimic_ideas_pendulum/random_size_cap_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -956.298 | -956.313 | -0.0146 | 0.0030 | no | got worse |
| rand1 | scale_param | | | | | no |  |
| rand2 | scale_param | | | | | no |  |
| rand3 | scale_param | -956.298 | -956.225 | +0.0737 | 0.0207 | yes |  |
| rand4 | scale_param | -956.225 | -955.840 | +0.3841 | 0.0780 | yes |  |
| rand5 | scale_param | -955.840 | -955.873 | -0.0321 | 0.0085 | no | got worse |
| rand6 | scale_param | | | | | no |  |
| rand7 | scale_param | -955.840 | -955.867 | -0.0269 | 0.0106 | no | got worse |
| rand8 | scale_param | -955.840 | -952.877 | +2.9630 | 0.5769 | yes |  |
| rand9 | scale_param | | | | | no |  |
| rand10 | scale_param | -952.877 | -952.884 | -0.0069 | 0.0037 | no | got worse |
| rand11 | scale_param | -952.877 | -954.172 | -1.2942 | 0.2999 | no | got worse |
| rand12 | scale_param | -952.877 | -953.302 | -0.4247 | 0.1107 | no | got worse |
| rand13 | scale_param | | | | | no |  |
| rand14 | scale_param | -952.877 | -952.897 | -0.0192 | 0.0063 | no | got worse |
| rand15 | scale_param | | | | | no |  |
| rand16 | scale_param | -952.877 | -954.365 | -1.4871 | 0.2369 | no | got worse |
| rand17 | scale_param | -952.877 | -953.488 | -0.6108 | 0.1396 | no | got worse |
| rand18 | scale_param | -952.877 | -953.628 | -0.7503 | 0.1622 | no | got worse |
| rand19 | scale_param | -952.877 | -950.439 | +2.4384 | 0.5763 | yes |  |

## random_size_cap (results/agentmimic_ideas_pendulum/random_size_cap_run5/)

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
| rand8 | scale_param | | | | | no |  |
| rand9 | scale_param | -1008.220 | -1008.243 | -0.0225 | 0.0071 | no | got worse |
| rand10 | scale_param | -1008.220 | -1008.863 | -0.6424 | 0.2369 | no | got worse |
| rand11 | scale_param | | | | | no |  |
| rand12 | scale_param | -1008.220 | -1009.207 | -0.9867 | 0.3157 | no | got worse |
| rand13 | scale_param | -1008.220 | -1008.304 | -0.0840 | 0.0475 | no | got worse |
| rand14 | scale_param | | | | | no |  |
| rand15 | scale_param | -1008.220 | -1009.780 | -1.5598 | 0.4059 | no | got worse |
| rand16 | scale_param | -1008.220 | -1013.559 | -5.3382 | 1.5028 | no | got worse |
| rand17 | scale_param | -1008.220 | -1008.226 | -0.0058 | 0.0018 | no | got worse |
| rand18 | scale_param | -1008.220 | -1008.178 | +0.0422 | 0.0098 | yes |  |
| rand19 | scale_param | -1008.178 | -998.492 | +9.6858 | 2.3685 | yes |  |

## random_size_cap (results/agentmimic_ideas_pendulum/random_size_cap_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1016.682 | -1016.675 | +0.0073 | 0.0096 | no | gain not larger than noise |
| rand1 | scale_param | | | | | no |  |
| rand2 | scale_param | -1016.682 | -1016.679 | +0.0035 | 0.0027 | yes |  |
| rand3 | scale_param | -1016.679 | -1016.440 | +0.2385 | 0.1138 | yes |  |
| rand4 | scale_param | -1016.440 | -1018.910 | -2.4695 | 0.8936 | no | got worse |
| rand5 | scale_param | -1016.440 | -1016.197 | +0.2437 | 0.0919 | yes |  |
| rand6 | scale_param | | | | | no |  |
| rand7 | scale_param | | | | | no |  |
| rand8 | scale_param | | | | | no |  |
| rand9 | scale_param | | | | | no |  |
| rand10 | scale_param | -1016.197 | -1016.239 | -0.0425 | 0.0182 | no | got worse |
| rand11 | scale_param | -1016.197 | -1016.265 | -0.0679 | 0.0960 | no | got worse |
| rand12 | scale_param | -1016.197 | -1016.192 | +0.0048 | 0.0022 | yes |  |
| rand13 | scale_param | -1016.192 | -1016.948 | -0.7560 | 0.2947 | no | got worse |
| rand14 | scale_param | -1016.192 | -1012.577 | +3.6153 | 1.5713 | yes |  |
| rand15 | scale_param | | | | | no |  |
| rand16 | scale_param | | | | | no |  |
| rand17 | scale_param | -1012.577 | -1012.575 | +0.0016 | 0.0012 | yes |  |
| rand18 | scale_param | -1012.575 | -1010.578 | +1.9973 | 0.8612 | yes |  |
| rand19 | scale_param | -1010.578 | -1010.381 | +0.1971 | 0.0806 | yes |  |

## random_size_cap (results/agentmimic_ideas_pendulum/random_size_cap_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | | | | | no |  |
| rand1 | scale_param | -959.194 | -956.241 | +2.9526 | 0.4885 | yes |  |
| rand2 | scale_param | -956.241 | -944.256 | +11.9858 | 2.6644 | yes |  |
| rand3 | scale_param | | | | | no |  |
| rand4 | scale_param | -944.256 | -944.189 | +0.0669 | 0.0233 | yes |  |
| rand5 | scale_param | -944.189 | -948.128 | -3.9395 | 1.1029 | no | got worse |
| rand6 | scale_param | -944.189 | -944.192 | -0.0030 | 0.0052 | no | got worse |
| rand7 | scale_param | -944.189 | -942.196 | +1.9930 | 0.6951 | yes |  |
| rand8 | scale_param | -942.196 | -942.089 | +0.1072 | 0.0447 | yes |  |
| rand9 | scale_param | | | | | no |  |
| rand10 | scale_param | -942.089 | -943.741 | -1.6528 | 0.6238 | no | got worse |
| rand11 | scale_param | -942.089 | -942.370 | -0.2819 | 0.1262 | no | got worse |
| rand12 | scale_param | -942.089 | -942.209 | -0.1202 | 0.0597 | no | got worse |
| rand13 | scale_param | | | | | no |  |
| rand14 | scale_param | -942.089 | -942.065 | +0.0238 | 0.0120 | yes |  |
| rand15 | scale_param | | | | | no |  |
| rand16 | scale_param | -942.065 | -942.072 | -0.0069 | 0.0029 | no | got worse |
| rand17 | scale_param | -942.065 | -943.509 | -1.4443 | 0.5597 | no | got worse |
| rand18 | scale_param | -942.065 | -936.761 | +5.3041 | 1.9245 | yes |  |
| rand19 | scale_param | | | | | no |  |

## random_size_cap (results/agentmimic_ideas_pendulum/random_size_cap_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1013.101 | -1013.580 | -0.4790 | 0.1602 | no | got worse |
| rand1 | scale_param | -1013.101 | -1017.332 | -4.2302 | 0.9513 | no | got worse |
| rand2 | scale_param | -1013.101 | -1013.446 | -0.3449 | 0.1271 | no | got worse |
| rand3 | scale_param | -1013.101 | -1013.222 | -0.1203 | 0.0529 | no | got worse |
| rand4 | scale_param | -1013.101 | -1013.488 | -0.3867 | 0.2482 | no | got worse |
| rand5 | scale_param | -1013.101 | -1011.544 | +1.5573 | 0.3909 | yes |  |
| rand6 | scale_param | | | | | no |  |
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

## random_size_cap (results/agentmimic_ideas_pendulum/random_size_cap_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -955.000 | -956.415 | -1.4148 | 0.4020 | no | got worse |
| rand1 | scale_param | -955.000 | -948.306 | +6.6939 | 2.6085 | yes |  |
| rand2 | scale_param | -948.306 | -949.016 | -0.7103 | 0.2594 | no | got worse |
| rand3 | scale_param | | | | | no |  |
| rand4 | scale_param | | | | | no |  |
| rand5 | scale_param | -948.306 | -948.283 | +0.0228 | 0.0082 | yes |  |
| rand6 | scale_param | -948.283 | -948.200 | +0.0828 | 0.0345 | yes |  |
| rand7 | scale_param | -948.200 | -944.022 | +4.1785 | 1.3011 | yes |  |
| rand8 | scale_param | | | | | no |  |
| rand9 | scale_param | | | | | no |  |
| rand10 | scale_param | -944.022 | -943.197 | +0.8246 | 0.2710 | yes |  |
| rand11 | scale_param | -943.197 | -942.723 | +0.4742 | 0.1255 | yes |  |
| rand12 | scale_param | -942.723 | -944.406 | -1.6828 | 0.4620 | no | got worse |
| rand13 | scale_param | -942.723 | -942.688 | +0.0352 | 0.0405 | no | gain not larger than noise |
| rand14 | scale_param | | | | | no |  |
| rand15 | scale_param | | | | | no |  |
| rand16 | scale_param | -942.723 | -942.403 | +0.3202 | 0.0845 | yes |  |
| rand17 | scale_param | -942.403 | -943.532 | -1.1293 | 0.3498 | no | got worse |
| rand18 | scale_param | -942.403 | -943.851 | -1.4478 | 0.4526 | no | got worse |
| rand19 | scale_param | | | | | no |  |

## v1_robust_gate_am_rule (results/agentmimic_ideas_pendulum/v1_robust_gate_am_rule_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1037.202 | -987.831 | +49.3703 | 12.1068 | yes |  |
| scale_output:k=1.5 | scale_output | -987.831 | -940.786 | +47.0456 | 10.9304 | yes |  |
| scale_output:k=2.0 | scale_output | -940.786 | -794.495 | +146.2909 | 97.9941 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -794.495 | -186.999 | +607.4956 | 106.8173 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -186.999 | -794.495 | -607.4956 | 106.8173 | no | not better |

## v1_robust_gate_am_rule (results/agentmimic_ideas_pendulum/v1_robust_gate_am_rule_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -934.726 | -886.104 | +48.6212 | 9.2264 | yes |  |
| scale_output:k=1.5 | scale_output | -886.104 | -850.117 | +35.9874 | 7.1954 | yes |  |
| scale_output:k=2.0 | scale_output | -850.117 | -769.317 | +80.7997 | 66.4384 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -769.317 | -167.764 | +601.5531 | 56.8756 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -167.764 | -769.317 | -601.5531 | 56.8756 | no | not better |

## v1_robust_gate_am_rule (results/agentmimic_ideas_pendulum/v1_robust_gate_am_rule_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -935.193 | -899.256 | +35.9367 | 15.0684 | yes |  |
| scale_output:k=1.5 | scale_output | -899.256 | -848.383 | +50.8737 | 13.6037 | yes |  |
| scale_output:k=2.0 | scale_output | -848.383 | -751.706 | +96.6768 | 74.7104 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -751.706 | -187.796 | +563.9096 | 100.4619 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -187.796 | -751.706 | -563.9096 | 100.4619 | no | not better |

## v1_robust_gate_am_rule (results/agentmimic_ideas_pendulum/v1_robust_gate_am_rule_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -931.121 | -887.669 | +43.4524 | 9.3115 | yes |  |
| scale_output:k=1.5 | scale_output | -887.669 | -840.301 | +47.3679 | 10.1718 | yes |  |
| scale_output:k=2.0 | scale_output | -840.301 | -820.186 | +20.1148 | 27.5136 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -820.186 | -162.898 | +657.2888 | 60.9327 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -162.898 | -820.186 | -657.2888 | 60.9327 | no | not better |

## v1_robust_gate_am_rule (results/agentmimic_ideas_pendulum/v1_robust_gate_am_rule_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -956.298 | -914.582 | +41.7164 | 9.9634 | yes |  |
| scale_output:k=1.5 | scale_output | -914.582 | -867.724 | +46.8581 | 11.0133 | yes |  |
| scale_output:k=2.0 | scale_output | -867.724 | -786.476 | +81.2478 | 33.8466 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -786.476 | -216.828 | +569.6483 | 114.8442 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -216.828 | -786.476 | -569.6483 | 114.8442 | no | not better |

## v1_robust_gate_am_rule (results/agentmimic_ideas_pendulum/v1_robust_gate_am_rule_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1009.109 | -959.612 | +49.4969 | 6.6838 | yes |  |
| scale_output:k=1.5 | scale_output | -959.612 | -914.609 | +45.0029 | 10.2764 | yes |  |
| scale_output:k=2.0 | scale_output | -914.609 | -838.448 | +76.1611 | 58.4425 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -838.448 | -164.017 | +674.4312 | 93.3729 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -164.017 | -838.448 | -674.4312 | 93.3729 | no | not better |

## v1_robust_gate_am_rule (results/agentmimic_ideas_pendulum/v1_robust_gate_am_rule_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1016.682 | -972.837 | +43.8456 | 12.4512 | yes |  |
| scale_output:k=1.5 | scale_output | -972.837 | -921.937 | +50.8998 | 9.8719 | yes |  |
| scale_output:k=2.0 | scale_output | -921.937 | -899.502 | +22.4350 | 31.6537 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -899.502 | -202.883 | +696.6185 | 74.2475 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -202.883 | -899.502 | -696.6185 | 74.2475 | no | not better |

## v1_robust_gate_am_rule (results/agentmimic_ideas_pendulum/v1_robust_gate_am_rule_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -959.194 | -914.444 | +44.7499 | 9.2914 | yes |  |
| scale_output:k=1.5 | scale_output | -914.444 | -868.648 | +45.7960 | 14.1456 | yes |  |
| scale_output:k=2.0 | scale_output | -868.648 | -794.776 | +73.8719 | 54.3697 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -794.776 | -184.829 | +609.9466 | 69.8718 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -184.829 | -794.776 | -609.9466 | 69.8718 | no | not better |

## v1_robust_gate_am_rule (results/agentmimic_ideas_pendulum/v1_robust_gate_am_rule_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1013.101 | -971.286 | +41.8157 | 9.3623 | yes |  |
| scale_output:k=1.5 | scale_output | -971.286 | -919.834 | +51.4516 | 8.0609 | yes |  |
| scale_output:k=2.0 | scale_output | -919.834 | -840.189 | +79.6452 | 49.2821 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -840.189 | -198.101 | +642.0875 | 78.7499 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -198.101 | -840.189 | -642.0875 | 78.7499 | no | not better |

## v1_robust_gate_am_rule (results/agentmimic_ideas_pendulum/v1_robust_gate_am_rule_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -955.000 | -909.346 | +45.6541 | 9.5352 | yes |  |
| scale_output:k=1.5 | scale_output | -909.346 | -867.603 | +41.7423 | 7.8046 | yes |  |
| scale_output:k=2.0 | scale_output | -867.603 | -736.929 | +130.6741 | 81.1045 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -736.929 | -175.812 | +561.1170 | 122.7684 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -175.812 | -736.929 | -561.1170 | 122.7684 | no | not better |

## v1_robust_gate (results/agentmimic_ideas_pendulum/v1_robust_gate_run0/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1037.202 | -987.831 | +49.3703 | 12.1068 | yes |  |
| scale_output:k=1.5 | scale_output | -987.831 | -940.786 | +47.0456 | 10.9304 | yes |  |
| scale_output:k=2.0 | scale_output | -940.786 | -794.495 | +146.2909 | 97.9941 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -794.495 | -186.999 | +607.4956 | 106.8173 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -186.999 | -794.495 | -607.4956 | 106.8173 | no | got worse |

## v1_robust_gate (results/agentmimic_ideas_pendulum/v1_robust_gate_run1/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -934.726 | -886.104 | +48.6212 | 9.2264 | yes |  |
| scale_output:k=1.5 | scale_output | -886.104 | -850.117 | +35.9874 | 7.1954 | yes |  |
| scale_output:k=2.0 | scale_output | -850.117 | -769.317 | +80.7997 | 66.4384 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -769.317 | -167.764 | +601.5531 | 56.8756 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -167.764 | -769.317 | -601.5531 | 56.8756 | no | got worse |

## v1_robust_gate (results/agentmimic_ideas_pendulum/v1_robust_gate_run2/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -935.193 | -899.256 | +35.9367 | 15.0684 | yes |  |
| scale_output:k=1.5 | scale_output | -899.256 | -848.383 | +50.8737 | 13.6037 | yes |  |
| scale_output:k=2.0 | scale_output | -848.383 | -751.706 | +96.6768 | 74.7104 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -751.706 | -187.796 | +563.9096 | 100.4619 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -187.796 | -751.706 | -563.9096 | 100.4619 | no | got worse |

## v1_robust_gate (results/agentmimic_ideas_pendulum/v1_robust_gate_run3/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -931.121 | -887.669 | +43.4524 | 9.3115 | yes |  |
| scale_output:k=1.5 | scale_output | -887.669 | -840.301 | +47.3679 | 10.1718 | yes |  |
| scale_output:k=2.0 | scale_output | -840.301 | -820.186 | +20.1148 | 27.5136 | no | gain not larger than noise |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -840.301 | -162.735 | +677.5658 | 66.9075 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -162.735 | -840.301 | -677.5658 | 66.9075 | no | got worse |

## v1_robust_gate (results/agentmimic_ideas_pendulum/v1_robust_gate_run4/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -956.298 | -914.582 | +41.7164 | 9.9634 | yes |  |
| scale_output:k=1.5 | scale_output | -914.582 | -867.724 | +46.8581 | 11.0133 | yes |  |
| scale_output:k=2.0 | scale_output | -867.724 | -786.476 | +81.2478 | 33.8466 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -786.476 | -216.828 | +569.6483 | 114.8442 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -216.828 | -786.476 | -569.6483 | 114.8442 | no | got worse |

## v1_robust_gate (results/agentmimic_ideas_pendulum/v1_robust_gate_run5/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1009.109 | -959.612 | +49.4969 | 6.6838 | yes |  |
| scale_output:k=1.5 | scale_output | -959.612 | -914.609 | +45.0029 | 10.2764 | yes |  |
| scale_output:k=2.0 | scale_output | -914.609 | -838.448 | +76.1611 | 58.4425 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -838.448 | -164.017 | +674.4312 | 93.3729 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -164.017 | -838.448 | -674.4312 | 93.3729 | no | got worse |

## v1_robust_gate (results/agentmimic_ideas_pendulum/v1_robust_gate_run6/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1016.682 | -972.837 | +43.8456 | 12.4512 | yes |  |
| scale_output:k=1.5 | scale_output | -972.837 | -921.937 | +50.8998 | 9.8719 | yes |  |
| scale_output:k=2.0 | scale_output | -921.937 | -899.502 | +22.4350 | 31.6537 | no | gain not larger than noise |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -921.937 | -202.838 | +719.0992 | 72.0268 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -202.838 | -921.937 | -719.0992 | 72.0268 | no | got worse |

## v1_robust_gate (results/agentmimic_ideas_pendulum/v1_robust_gate_run7/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -959.194 | -914.444 | +44.7499 | 9.2914 | yes |  |
| scale_output:k=1.5 | scale_output | -914.444 | -868.648 | +45.7960 | 14.1456 | yes |  |
| scale_output:k=2.0 | scale_output | -868.648 | -794.776 | +73.8719 | 54.3697 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -794.776 | -184.829 | +609.9466 | 69.8718 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -184.829 | -794.776 | -609.9466 | 69.8718 | no | got worse |

## v1_robust_gate (results/agentmimic_ideas_pendulum/v1_robust_gate_run8/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1013.101 | -971.286 | +41.8157 | 9.3623 | yes |  |
| scale_output:k=1.5 | scale_output | -971.286 | -919.834 | +51.4516 | 8.0609 | yes |  |
| scale_output:k=2.0 | scale_output | -919.834 | -840.189 | +79.6452 | 49.2821 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -840.189 | -198.101 | +642.0875 | 78.7499 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -198.101 | -840.189 | -642.0875 | 78.7499 | no | got worse |

## v1_robust_gate (results/agentmimic_ideas_pendulum/v1_robust_gate_run9/)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -955.000 | -909.346 | +45.6541 | 9.5352 | yes |  |
| scale_output:k=1.5 | scale_output | -909.346 | -867.603 | +41.7423 | 7.8046 | yes |  |
| scale_output:k=2.0 | scale_output | -867.603 | -736.929 | +130.6741 | 81.1045 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -736.929 | -175.812 | +561.1170 | 122.7684 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -175.812 | -736.929 | -561.1170 | 122.7684 | no | got worse |
