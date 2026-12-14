# Results

Mean +- std across runs (each run itself averages its seeds).

## toy_arm/source/test/seeds+2000000

| run | n runs | error start | error end | fails start | fails end | weights changed | edits kept |
|---|---|---|---|---|---|---|---|
| agent | 3 | 0.032 +- 0.001 | 0.132 +- 0.000 | 1.958 +- 0.156 | 220.292 +- 2.611 | 0.00% | 5.0 |
| agent_weak | 3 | 0.032 +- 0.001 | 0.132 +- 0.000 | 1.958 +- 0.156 | 220.292 +- 2.611 | 0.00% | 5.0 |
| random | 3 | 0.032 +- 0.001 | 0.048 +- 0.012 | 1.958 +- 0.156 | 8.042 +- 6.303 | 2.79% | 5.7 |
| random_weak | 3 | 0.032 +- 0.001 | 0.060 +- 0.014 | 1.958 +- 0.156 | 25.083 +- 18.934 | 4.36% | 13.0 |
| finetune | 3 | 0.032 +- 0.001 | 0.125 +- 0.003 | 1.958 +- 0.156 | 179.167 +- 8.429 | 100.00% | 1.0 |

![toy_arm/source/test/seeds+2000000](toy_arm_source_test_seeds_2000000.png)

## toy_arm/target/test/seeds+2000000

| run | n runs | error start | error end | fails start | fails end | weights changed | edits kept |
|---|---|---|---|---|---|---|---|
| agent | 3 | 0.160 +- 0.001 | 0.040 +- 0.000 | 212.083 +- 1.736 | 5.083 +- 0.118 | 0.00% | 5.0 |
| agent_weak | 3 | 0.160 +- 0.001 | 0.040 +- 0.000 | 212.083 +- 1.736 | 5.083 +- 0.118 | 0.00% | 5.0 |
| random | 3 | 0.160 +- 0.001 | 0.145 +- 0.006 | 212.083 +- 1.736 | 164.375 +- 16.780 | 2.79% | 5.7 |
| random_weak | 3 | 0.160 +- 0.001 | 0.143 +- 0.007 | 212.083 +- 1.736 | 161.042 +- 18.271 | 4.36% | 13.0 |
| finetune | 3 | 0.160 +- 0.001 | 0.070 +- 0.002 | 212.083 +- 1.736 | 43.125 +- 5.842 | 100.00% | 1.0 |

![toy_arm/target/test/seeds+2000000](toy_arm_target_test_seeds_2000000.png)

## toy_arm/target_sim2/test/seeds+2000000

| run | n runs | error start | error end | fails start | fails end | weights changed | edits kept |
|---|---|---|---|---|---|---|---|
| agent | 3 | 0.195 +- 0.003 | 0.078 +- 0.001 | 224.458 +- 1.549 | 37.083 +- 0.981 | 0.00% | 5.0 |
| agent_weak | 3 | 0.195 +- 0.003 | 0.078 +- 0.001 | 224.458 +- 1.549 | 37.083 +- 0.981 | 0.00% | 5.0 |
| random | 3 | 0.195 +- 0.003 | 0.178 +- 0.007 | 224.458 +- 1.549 | 199.833 +- 9.602 | 2.79% | 5.7 |
| random_weak | 3 | 0.195 +- 0.003 | 0.176 +- 0.008 | 224.458 +- 1.549 | 198.458 +- 10.201 | 4.36% | 13.0 |
| finetune | 3 | 0.195 +- 0.003 | 0.129 +- 0.002 | 224.458 +- 1.549 | 140.792 +- 3.573 | 100.00% | 1.0 |

![toy_arm/target_sim2/test/seeds+2000000](toy_arm_target_sim2_test_seeds_2000000.png)

# Every claim, per run

## agent (outputs/toy_suite/agent_run0)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.165 | 0.327 | -0.1620 | 0.0033 | no | guard metric 'fails' got worse (27.875 -> 40.000) |
| c2 | bundle | 0.165 | 0.088 | +0.0772 | 0.0038 | yes |  |
| c3 | scale_output | 0.088 | 0.198 | -0.1096 | 0.0032 | no | guard metric 'fails' got worse (9.375 -> 16.125) |
| c4 | fit_output_map | 0.088 | 0.069 | +0.0195 | 0.0022 | yes |  |
| c5 | scale_param | 0.069 | 0.604 | -0.5355 | 0.0042 | no | guard metric 'fails' got worse (6.000 -> 40.000) |
| scale_output:k=1.25 | scale_output | 0.069 | 0.054 | +0.0144 | 0.0009 | yes |  |
| scale_output:k=1.5 | scale_output | 0.054 | 0.040 | +0.0140 | 0.0010 | yes |  |
| scale_output:k=2.0 | scale_output | 0.040 | 0.030 | +0.0101 | 0.0017 | yes |  |

## agent_weak (outputs/toy_suite/agent_weak_run0)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.165 | 0.327 | -0.1620 | 0.0033 | no |  |
| c2 | bundle | 0.165 | 0.088 | +0.0772 | 0.0038 | yes |  |
| c3 | scale_output | 0.088 | 0.198 | -0.1096 | 0.0032 | no |  |
| c4 | fit_output_map | 0.088 | 0.069 | +0.0195 | 0.0022 | yes |  |
| c5 | scale_param | 0.069 | 0.604 | -0.5355 | 0.0042 | no |  |
| scale_output:k=1.25 | scale_output | 0.069 | 0.054 | +0.0144 | 0.0009 | yes |  |
| scale_output:k=1.5 | scale_output | 0.054 | 0.040 | +0.0140 | 0.0010 | yes |  |
| scale_output:k=2.0 | scale_output | 0.040 | 0.030 | +0.0101 | 0.0017 | yes |  |

## random (outputs/toy_suite/random_run0)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.165 | 0.195 | -0.0299 | 0.0028 | no | guard metric 'fails' got worse (27.875 -> 29.875) |
| rand1 | scale_param | 0.165 | 0.170 | -0.0040 | 0.0005 | no | got worse |
| rand2 | scale_param | 0.165 | 0.169 | -0.0038 | 0.0007 | no | guard metric 'fails' got worse (27.875 -> 29.500) |
| rand3 | scale_param | 0.165 | 0.168 | -0.0023 | 0.0001 | no | guard metric 'fails' got worse (27.875 -> 28.000) |
| rand4 | scale_param | 0.165 | 0.166 | -0.0000 | 0.0000 | no | got worse |
| rand5 | scale_param | 0.165 | 0.169 | -0.0040 | 0.0017 | no | guard metric 'fails' got worse (27.875 -> 28.000) |
| rand6 | scale_param | 0.165 | 0.165 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand7 | scale_param | 0.165 | 0.161 | +0.0046 | 0.0006 | yes |  |
| rand8 | scale_param | 0.161 | 0.160 | +0.0006 | 0.0000 | no | gain not larger than noise |
| rand9 | scale_param | 0.161 | 0.161 | +0.0004 | 0.0001 | no | gain not larger than noise |
| rand10 | scale_param | 0.161 | 0.158 | +0.0032 | 0.0003 | yes |  |
| rand11 | scale_param | 0.158 | 0.159 | -0.0012 | 0.0002 | no | guard metric 'fails' got worse (26.500 -> 26.875) |
| rand12 | scale_param | 0.158 | 0.158 | -0.0006 | 0.0000 | no | got worse |
| rand13 | scale_param | 0.158 | 0.157 | +0.0005 | 0.0001 | no | gain not larger than noise |
| rand14 | scale_param | 0.158 | 0.158 | -0.0000 | 0.0000 | no | got worse |
| rand15 | scale_param | 0.158 | 0.167 | -0.0089 | 0.0027 | no | guard metric 'fails' got worse (26.500 -> 26.750) |
| rand16 | scale_param | 0.158 | 0.154 | +0.0035 | 0.0027 | yes |  |
| rand17 | scale_param | 0.154 | 0.178 | -0.0243 | 0.0045 | no | guard metric 'fails' got worse (25.875 -> 26.625) |
| rand18 | scale_param | 0.154 | 0.154 | -0.0000 | 0.0000 | no | got worse |
| rand19 | scale_param | 0.154 | 0.155 | -0.0009 | 0.0001 | no | guard metric 'fails' got worse (25.875 -> 26.125) |
| rand20 | scale_param | 0.154 | 0.153 | +0.0011 | 0.0002 | no | gain not larger than noise |
| rand21 | scale_param | 0.154 | 0.153 | +0.0010 | 0.0002 | no | gain not larger than noise |
| rand22 | scale_param | 0.154 | 0.162 | -0.0082 | 0.0002 | no | guard metric 'fails' got worse (25.875 -> 27.125) |
| rand23 | scale_param | 0.154 | 0.161 | -0.0072 | 0.0002 | no | guard metric 'fails' got worse (25.875 -> 27.000) |
| rand24 | scale_param | 0.154 | 0.151 | +0.0029 | 0.0001 | yes |  |
| rand25 | scale_param | 0.151 | 0.151 | -0.0001 | 0.0000 | no | got worse |
| rand26 | scale_param | 0.151 | 0.149 | +0.0025 | 0.0005 | yes |  |
| rand27 | scale_param | 0.149 | 0.142 | +0.0064 | 0.0002 | yes |  |
| rand28 | scale_param | 0.142 | 0.144 | -0.0011 | 0.0032 | no | got worse |
| rand29 | scale_param | 0.142 | 0.138 | +0.0048 | 0.0002 | yes |  |

## random_weak (outputs/toy_suite/random_weak_run0)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.165 | 0.195 | -0.0299 | 0.0028 | no |  |
| rand1 | scale_param | 0.165 | 0.170 | -0.0040 | 0.0005 | no |  |
| rand2 | scale_param | 0.165 | 0.169 | -0.0038 | 0.0007 | no |  |
| rand3 | scale_param | 0.165 | 0.168 | -0.0023 | 0.0001 | no |  |
| rand4 | scale_param | 0.165 | 0.166 | -0.0000 | 0.0000 | no |  |
| rand5 | scale_param | 0.165 | 0.169 | -0.0040 | 0.0017 | no |  |
| rand6 | scale_param | 0.165 | 0.165 | +0.0002 | 0.0000 | yes |  |
| rand7 | scale_param | 0.165 | 0.161 | +0.0045 | 0.0006 | yes |  |
| rand8 | scale_param | 0.161 | 0.160 | +0.0006 | 0.0000 | yes |  |
| rand9 | scale_param | 0.160 | 0.160 | +0.0004 | 0.0001 | yes |  |
| rand10 | scale_param | 0.160 | 0.157 | +0.0032 | 0.0003 | yes |  |
| rand11 | scale_param | 0.157 | 0.158 | -0.0012 | 0.0002 | no |  |
| rand12 | scale_param | 0.157 | 0.157 | -0.0006 | 0.0000 | no |  |
| rand13 | scale_param | 0.157 | 0.156 | +0.0005 | 0.0001 | yes |  |
| rand14 | scale_param | 0.156 | 0.156 | -0.0000 | 0.0000 | no |  |
| rand15 | scale_param | 0.156 | 0.165 | -0.0090 | 0.0026 | no |  |
| rand16 | scale_param | 0.156 | 0.152 | +0.0035 | 0.0026 | yes |  |
| rand17 | scale_param | 0.152 | 0.177 | -0.0243 | 0.0044 | no |  |
| rand18 | scale_param | 0.152 | 0.153 | -0.0000 | 0.0000 | no |  |
| rand19 | scale_param | 0.152 | 0.153 | -0.0009 | 0.0001 | no |  |
| rand20 | scale_param | 0.152 | 0.151 | +0.0011 | 0.0002 | yes |  |
| rand21 | scale_param | 0.151 | 0.151 | +0.0007 | 0.0002 | yes |  |
| rand22 | scale_param | 0.151 | 0.159 | -0.0080 | 0.0002 | no |  |
| rand23 | scale_param | 0.151 | 0.158 | -0.0074 | 0.0002 | no |  |
| rand24 | scale_param | 0.151 | 0.148 | +0.0029 | 0.0001 | yes |  |
| rand25 | scale_param | 0.148 | 0.148 | -0.0001 | 0.0000 | no |  |
| rand26 | scale_param | 0.148 | 0.147 | +0.0011 | 0.0004 | yes |  |
| rand27 | scale_param | 0.147 | 0.141 | +0.0061 | 0.0002 | yes |  |
| rand28 | scale_param | 0.141 | 0.143 | -0.0022 | 0.0039 | no |  |
| rand29 | scale_param | 0.141 | 0.136 | +0.0045 | 0.0002 | yes |  |

## finetune (outputs/toy_suite/finetune_run0)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=0 | finetune_teacher | 0.165 | 0.076 | +0.0891 | 0.0031 | yes |  |

## agent (outputs/toy_suite/agent_run1)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.161 | 0.328 | -0.1673 | 0.0029 | no | guard metric 'fails' got worse (28.625 -> 40.000) |
| c2 | bundle | 0.161 | 0.090 | +0.0713 | 0.0081 | yes |  |
| c3 | scale_output | 0.090 | 0.202 | -0.1123 | 0.0041 | no | guard metric 'fails' got worse (9.375 -> 17.250) |
| c4 | fit_output_map | 0.090 | 0.067 | +0.0229 | 0.0039 | yes |  |
| c5 | scale_param | 0.067 | 0.606 | -0.5389 | 0.0043 | no | guard metric 'fails' got worse (5.750 -> 40.000) |
| scale_output:k=1.25 | scale_output | 0.067 | 0.053 | +0.0145 | 0.0004 | yes |  |
| scale_output:k=1.5 | scale_output | 0.053 | 0.039 | +0.0136 | 0.0011 | yes |  |
| scale_output:k=2.0 | scale_output | 0.039 | 0.029 | +0.0098 | 0.0019 | yes |  |

## agent_weak (outputs/toy_suite/agent_weak_run1)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.161 | 0.328 | -0.1673 | 0.0029 | no |  |
| c2 | bundle | 0.161 | 0.090 | +0.0713 | 0.0081 | yes |  |
| c3 | scale_output | 0.090 | 0.202 | -0.1123 | 0.0041 | no |  |
| c4 | fit_output_map | 0.090 | 0.067 | +0.0229 | 0.0039 | yes |  |
| c5 | scale_param | 0.067 | 0.606 | -0.5389 | 0.0043 | no |  |
| scale_output:k=1.25 | scale_output | 0.067 | 0.053 | +0.0145 | 0.0004 | yes |  |
| scale_output:k=1.5 | scale_output | 0.053 | 0.039 | +0.0136 | 0.0011 | yes |  |
| scale_output:k=2.0 | scale_output | 0.039 | 0.029 | +0.0098 | 0.0019 | yes |  |

## random (outputs/toy_suite/random_run1)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.161 | 0.161 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand1 | scale_param | 0.161 | 0.162 | -0.0004 | 0.0001 | no | got worse |
| rand2 | scale_param | 0.161 | 0.161 | -0.0000 | 0.0000 | no | got worse |
| rand3 | scale_param | 0.161 | 0.161 | -0.0001 | 0.0002 | no | got worse |
| rand4 | scale_param | 0.161 | 0.155 | +0.0059 | 0.0002 | yes |  |
| rand5 | scale_param | 0.155 | 0.153 | +0.0022 | 0.0001 | yes |  |
| rand6 | scale_param | 0.153 | 0.161 | -0.0084 | 0.0004 | no | guard metric 'fails' got worse (26.500 -> 28.250) |
| rand7 | scale_param | 0.153 | 0.153 | +0.0002 | 0.0000 | no | gain not larger than noise |
| rand8 | scale_param | 0.153 | 0.174 | -0.0207 | 0.0016 | no | guard metric 'fails' got worse (26.500 -> 27.500) |
| rand9 | scale_param | 0.153 | 0.231 | -0.0780 | 0.0027 | no | guard metric 'fails' got worse (26.500 -> 29.625) |
| rand10 | scale_param | 0.153 | 0.155 | -0.0018 | 0.0002 | no | got worse |
| rand11 | scale_param | 0.153 | 0.153 | -0.0000 | 0.0000 | no | got worse |
| rand12 | scale_param | 0.153 | 0.157 | -0.0035 | 0.0002 | no | guard metric 'fails' got worse (26.500 -> 28.125) |
| rand13 | scale_param | 0.153 | 0.152 | +0.0007 | 0.0003 | no | guard metric 'fails' got worse (26.500 -> 27.250) |
| rand14 | scale_param | 0.153 | 0.167 | -0.0142 | 0.0006 | no | guard metric 'fails' got worse (26.500 -> 29.000) |
| rand15 | scale_param | 0.153 | 0.153 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand16 | scale_param | 0.153 | 0.154 | -0.0010 | 0.0000 | no | got worse |
| rand17 | scale_param | 0.153 | 0.155 | -0.0015 | 0.0001 | no | guard metric 'fails' got worse (26.500 -> 26.625) |
| rand18 | scale_param | 0.153 | 0.153 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand19 | scale_param | 0.153 | 0.307 | -0.1535 | 0.0045 | no | guard metric 'fails' got worse (26.500 -> 33.625) |
| rand20 | scale_param | 0.153 | 0.153 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand21 | scale_param | 0.153 | 0.151 | +0.0017 | 0.0001 | no | gain not larger than noise |
| rand22 | scale_param | 0.153 | 0.153 | -0.0000 | 0.0000 | no | got worse |
| rand23 | scale_param | 0.153 | 0.157 | -0.0040 | 0.0002 | no | guard metric 'fails' got worse (26.500 -> 28.125) |
| rand24 | scale_param | 0.153 | 0.153 | -0.0003 | 0.0001 | no | got worse |
| rand25 | scale_param | 0.153 | 0.152 | +0.0012 | 0.0002 | no | gain not larger than noise |
| rand26 | scale_param | 0.153 | 0.149 | +0.0038 | 0.0027 | yes |  |
| rand27 | scale_param | 0.149 | 0.149 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand28 | scale_param | 0.149 | 0.153 | -0.0034 | 0.0005 | no | guard metric 'fails' got worse (25.000 -> 25.750) |
| rand29 | scale_param | 0.149 | 0.151 | -0.0018 | 0.0000 | no | guard metric 'fails' got worse (25.000 -> 25.250) |

## random_weak (outputs/toy_suite/random_weak_run1)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.161 | 0.161 | +0.0001 | 0.0000 | yes |  |
| rand1 | scale_param | 0.161 | 0.162 | -0.0004 | 0.0001 | no |  |
| rand2 | scale_param | 0.161 | 0.161 | -0.0000 | 0.0000 | no |  |
| rand3 | scale_param | 0.161 | 0.161 | -0.0001 | 0.0002 | no |  |
| rand4 | scale_param | 0.161 | 0.155 | +0.0059 | 0.0002 | yes |  |
| rand5 | scale_param | 0.155 | 0.153 | +0.0022 | 0.0001 | yes |  |
| rand6 | scale_param | 0.153 | 0.161 | -0.0084 | 0.0004 | no |  |
| rand7 | scale_param | 0.153 | 0.153 | +0.0002 | 0.0000 | yes |  |
| rand8 | scale_param | 0.153 | 0.174 | -0.0207 | 0.0016 | no |  |
| rand9 | scale_param | 0.153 | 0.231 | -0.0781 | 0.0027 | no |  |
| rand10 | scale_param | 0.153 | 0.155 | -0.0018 | 0.0001 | no |  |
| rand11 | scale_param | 0.153 | 0.153 | -0.0000 | 0.0000 | no |  |
| rand12 | scale_param | 0.153 | 0.156 | -0.0035 | 0.0002 | no |  |
| rand13 | scale_param | 0.153 | 0.152 | +0.0007 | 0.0003 | yes |  |
| rand14 | scale_param | 0.152 | 0.166 | -0.0140 | 0.0006 | no |  |
| rand15 | scale_param | 0.152 | 0.152 | +0.0000 | 0.0000 | yes |  |
| rand16 | scale_param | 0.152 | 0.153 | -0.0010 | 0.0000 | no |  |
| rand17 | scale_param | 0.152 | 0.154 | -0.0015 | 0.0001 | no |  |
| rand18 | scale_param | 0.152 | 0.152 | -0.0000 | 0.0000 | no |  |
| rand19 | scale_param | 0.152 | 0.306 | -0.1538 | 0.0046 | no |  |
| rand20 | scale_param | 0.152 | 0.152 | +0.0001 | 0.0000 | yes |  |
| rand21 | scale_param | 0.152 | 0.150 | +0.0017 | 0.0001 | yes |  |
| rand22 | scale_param | 0.150 | 0.150 | -0.0000 | 0.0000 | no |  |
| rand23 | scale_param | 0.150 | 0.155 | -0.0045 | 0.0003 | no |  |
| rand24 | scale_param | 0.150 | 0.151 | -0.0003 | 0.0001 | no |  |
| rand25 | scale_param | 0.150 | 0.149 | +0.0013 | 0.0002 | yes |  |
| rand26 | scale_param | 0.149 | 0.145 | +0.0038 | 0.0028 | yes |  |
| rand27 | scale_param | 0.145 | 0.145 | +0.0000 | 0.0000 | yes |  |
| rand28 | scale_param | 0.145 | 0.148 | -0.0031 | 0.0002 | no |  |
| rand29 | scale_param | 0.145 | 0.147 | -0.0019 | 0.0001 | no |  |

## finetune (outputs/toy_suite/finetune_run1)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=1 | finetune_teacher | 0.161 | 0.070 | +0.0915 | 0.0042 | yes |  |

## agent (outputs/toy_suite/agent_run2)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.166 | 0.331 | -0.1652 | 0.0040 | no | guard metric 'fails' got worse (29.750 -> 40.000) |
| c2 | bundle | 0.166 | 0.090 | +0.0752 | 0.0068 | yes |  |
| c3 | scale_output | 0.090 | 0.200 | -0.1094 | 0.0029 | no | guard metric 'fails' got worse (9.625 -> 15.625) |
| c4 | fit_output_map | 0.090 | 0.069 | +0.0209 | 0.0045 | yes |  |
| c5 | scale_param | 0.069 | 0.608 | -0.5387 | 0.0045 | no | guard metric 'fails' got worse (5.375 -> 40.000) |
| scale_output:k=1.25 | scale_output | 0.069 | 0.054 | +0.0151 | 0.0009 | yes |  |
| scale_output:k=1.5 | scale_output | 0.054 | 0.039 | +0.0152 | 0.0011 | yes |  |
| scale_output:k=2.0 | scale_output | 0.039 | 0.029 | +0.0102 | 0.0012 | yes |  |

## agent_weak (outputs/toy_suite/agent_weak_run2)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| c1 | input_affine | 0.166 | 0.331 | -0.1652 | 0.0040 | no |  |
| c2 | bundle | 0.166 | 0.090 | +0.0752 | 0.0068 | yes |  |
| c3 | scale_output | 0.090 | 0.200 | -0.1094 | 0.0029 | no |  |
| c4 | fit_output_map | 0.090 | 0.069 | +0.0209 | 0.0045 | yes |  |
| c5 | scale_param | 0.069 | 0.608 | -0.5387 | 0.0045 | no |  |
| scale_output:k=1.25 | scale_output | 0.069 | 0.054 | +0.0151 | 0.0009 | yes |  |
| scale_output:k=1.5 | scale_output | 0.054 | 0.039 | +0.0152 | 0.0011 | yes |  |
| scale_output:k=2.0 | scale_output | 0.039 | 0.029 | +0.0102 | 0.0012 | yes |  |

## random (outputs/toy_suite/random_run2)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.166 | 0.228 | -0.0630 | 0.0023 | no | guard metric 'fails' got worse (29.750 -> 32.000) |
| rand1 | scale_param | 0.166 | 0.164 | +0.0012 | 0.0001 | no | gain not larger than noise |
| rand2 | scale_param | 0.166 | 0.164 | +0.0015 | 0.0000 | no | guard metric 'fails' got worse (29.750 -> 29.875) |
| rand3 | scale_param | 0.166 | 0.321 | -0.1558 | 0.0045 | no | guard metric 'fails' got worse (29.750 -> 35.250) |
| rand4 | scale_param | 0.166 | 0.166 | -0.0000 | 0.0000 | no | got worse |
| rand5 | scale_param | 0.166 | 0.163 | +0.0024 | 0.0001 | yes |  |
| rand6 | scale_param | 0.163 | 0.168 | -0.0051 | 0.0001 | no | guard metric 'fails' got worse (29.125 -> 30.250) |
| rand7 | scale_param | 0.163 | 0.160 | +0.0030 | 0.0002 | yes |  |
| rand8 | scale_param | 0.160 | 0.151 | +0.0091 | 0.0004 | yes |  |
| rand9 | scale_param | 0.151 | 0.151 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand10 | scale_param | 0.151 | 0.151 | -0.0000 | 0.0000 | no | got worse |
| rand11 | scale_param | 0.151 | 0.155 | -0.0038 | 0.0001 | no | guard metric 'fails' got worse (26.875 -> 28.500) |
| rand12 | scale_param | 0.151 | 0.148 | +0.0035 | 0.0024 | yes |  |
| rand13 | scale_param | 0.148 | 0.149 | -0.0010 | 0.0005 | no | guard metric 'fails' got worse (25.250 -> 25.750) |
| rand14 | scale_param | 0.148 | 0.142 | +0.0056 | 0.0006 | yes |  |
| rand15 | scale_param | 0.142 | 0.143 | -0.0005 | 0.0015 | no | got worse |
| rand16 | scale_param | 0.142 | 0.142 | +0.0000 | 0.0001 | no | gain not larger than noise |
| rand17 | scale_param | 0.142 | 0.141 | +0.0011 | 0.0001 | no | gain not larger than noise |
| rand18 | scale_param | 0.142 | 0.142 | +0.0000 | 0.0000 | no | gain not larger than noise |
| rand19 | scale_param | 0.142 | 0.142 | -0.0001 | 0.0000 | no | guard metric 'fails' got worse (23.750 -> 23.875) |
| rand20 | scale_param | 0.142 | 0.142 | +0.0001 | 0.0000 | no | gain not larger than noise |
| rand21 | scale_param | 0.142 | 0.142 | -0.0000 | 0.0000 | no | got worse |
| rand22 | scale_param | 0.142 | 0.144 | -0.0019 | 0.0001 | no | guard metric 'fails' got worse (23.750 -> 24.250) |
| rand23 | scale_param | 0.142 | 0.139 | +0.0030 | 0.0002 | yes |  |
| rand24 | scale_param | 0.139 | 0.137 | +0.0017 | 0.0007 | no | gain not larger than noise |
| rand25 | scale_param | 0.139 | 0.138 | +0.0011 | 0.0001 | no | gain not larger than noise |
| rand26 | scale_param | 0.139 | 0.150 | -0.0112 | 0.0009 | no | guard metric 'fails' got worse (22.875 -> 25.500) |
| rand27 | scale_param | 0.139 | 0.139 | -0.0000 | 0.0000 | no | got worse |
| rand28 | scale_param | 0.139 | 0.141 | -0.0020 | 0.0001 | no | guard metric 'fails' got worse (22.875 -> 23.250) |
| rand29 | scale_param | 0.139 | 0.137 | +0.0024 | 0.0003 | yes |  |

## random_weak (outputs/toy_suite/random_weak_run2)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | 0.166 | 0.228 | -0.0630 | 0.0023 | no |  |
| rand1 | scale_param | 0.166 | 0.164 | +0.0012 | 0.0001 | yes |  |
| rand2 | scale_param | 0.164 | 0.163 | +0.0015 | 0.0000 | yes |  |
| rand3 | scale_param | 0.163 | 0.319 | -0.1558 | 0.0045 | no |  |
| rand4 | scale_param | 0.163 | 0.163 | -0.0000 | 0.0000 | no |  |
| rand5 | scale_param | 0.163 | 0.161 | +0.0024 | 0.0001 | yes |  |
| rand6 | scale_param | 0.161 | 0.166 | -0.0050 | 0.0001 | no |  |
| rand7 | scale_param | 0.161 | 0.157 | +0.0030 | 0.0002 | yes |  |
| rand8 | scale_param | 0.157 | 0.149 | +0.0087 | 0.0004 | yes |  |
| rand9 | scale_param | 0.149 | 0.149 | +0.0000 | 0.0000 | yes |  |
| rand10 | scale_param | 0.149 | 0.149 | -0.0000 | 0.0000 | no |  |
| rand11 | scale_param | 0.149 | 0.152 | -0.0037 | 0.0002 | no |  |
| rand12 | scale_param | 0.149 | 0.145 | +0.0034 | 0.0025 | yes |  |
| rand13 | scale_param | 0.145 | 0.146 | -0.0010 | 0.0005 | no |  |
| rand14 | scale_param | 0.145 | 0.140 | +0.0055 | 0.0006 | yes |  |
| rand15 | scale_param | 0.140 | 0.140 | -0.0005 | 0.0014 | no |  |
| rand16 | scale_param | 0.140 | 0.140 | +0.0000 | 0.0001 | yes |  |
| rand17 | scale_param | 0.140 | 0.139 | +0.0011 | 0.0001 | yes |  |
| rand18 | scale_param | 0.139 | 0.139 | -0.0000 | 0.0000 | no |  |
| rand19 | scale_param | 0.139 | 0.139 | -0.0001 | 0.0000 | no |  |
| rand20 | scale_param | 0.139 | 0.139 | +0.0001 | 0.0000 | yes |  |
| rand21 | scale_param | 0.139 | 0.139 | -0.0000 | 0.0000 | no |  |
| rand22 | scale_param | 0.139 | 0.141 | -0.0019 | 0.0002 | no |  |
| rand23 | scale_param | 0.139 | 0.136 | +0.0030 | 0.0001 | yes |  |
| rand24 | scale_param | 0.136 | 0.134 | +0.0013 | 0.0007 | yes |  |
| rand25 | scale_param | 0.134 | 0.133 | +0.0010 | 0.0001 | yes |  |
| rand26 | scale_param | 0.133 | 0.145 | -0.0115 | 0.0008 | no |  |
| rand27 | scale_param | 0.133 | 0.133 | -0.0000 | 0.0000 | no |  |
| rand28 | scale_param | 0.133 | 0.135 | -0.0014 | 0.0001 | no |  |
| rand29 | scale_param | 0.133 | 0.132 | +0.0016 | 0.0003 | yes |  |

## finetune (outputs/toy_suite/finetune_run2)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| finetune_teacher:seed=2 | finetune_teacher | 0.166 | 0.072 | +0.0936 | 0.0036 | yes |  |
