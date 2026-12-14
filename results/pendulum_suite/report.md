# Results

Mean +- std across runs (each run itself averages its seeds).

## gym/Pendulum-v1/{'g': 10.0}/seeds+2000000

| run | n runs | return start | return end | weights changed | edits kept |
|---|---|---|---|---|---|
| edits | 3 | -141.235 +- 7.409 | -142.098 +- 6.526 | 0.00% | 4.0 |
| random | 3 | -141.235 +- 7.409 | -342.000 +- 283.088 | 3.92% | 8.7 |

![gym/Pendulum-v1/{'g': 10.0}/seeds+2000000](gym_Pendulum_v1___g___10_0__seeds_2000000.png)

## gym/Pendulum-v1/{'g': 13.0}/seeds+2000000

| run | n runs | return start | return end | weights changed | edits kept |
|---|---|---|---|---|---|
| edits | 3 | -163.508 +- 6.230 | -163.309 +- 6.546 | 0.00% | 4.0 |
| random | 3 | -163.508 +- 6.230 | -358.059 +- 277.003 | 3.92% | 8.7 |

![gym/Pendulum-v1/{'g': 13.0}/seeds+2000000](gym_Pendulum_v1___g___13_0__seeds_2000000.png)

## gym/Pendulum-v1/{'g': 14.0}/seeds+2000000

| run | n runs | return start | return end | weights changed | edits kept |
|---|---|---|---|---|---|
| edits | 3 | -941.002 +- 27.556 | -173.737 +- 5.579 | 0.00% | 4.0 |
| random | 3 | -941.002 +- 27.556 | -777.862 +- 126.514 | 3.92% | 8.7 |

![gym/Pendulum-v1/{'g': 14.0}/seeds+2000000](gym_Pendulum_v1___g___14_0__seeds_2000000.png)

# Every claim, per run

## edits (outputs/pendulum_suite/edits_run0)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -875.355 | -839.687 | +35.6676 | 11.3909 | yes |  |
| scale_output:k=1.5 | scale_output | -839.687 | -794.167 | +45.5196 | 16.2214 | yes |  |
| scale_output:k=2.0 | scale_output | -794.167 | -728.658 | +65.5094 | 53.6477 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -728.658 | -167.886 | +560.7715 | 105.6582 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -167.886 | -728.658 | -560.7715 | 105.6582 | no | got worse |

## random (outputs/pendulum_suite/random_run0)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -875.355 | -964.777 | -89.4221 | 50.8283 | no | got worse |
| rand1 | scale_param | -875.355 | -874.194 | +1.1603 | 0.5597 | yes |  |
| rand2 | scale_param | -874.194 | -876.635 | -2.4412 | 1.0304 | no | got worse |
| rand3 | scale_param | -874.194 | -852.330 | +21.8642 | 7.3537 | yes |  |
| rand4 | scale_param | -852.330 | -844.305 | +8.0246 | 3.0275 | yes |  |
| rand5 | scale_param | -844.305 | -844.519 | -0.2132 | 0.1205 | no | got worse |
| rand6 | scale_param | -844.305 | -854.671 | -10.3658 | 3.5916 | no | got worse |
| rand7 | scale_param | -844.305 | -844.332 | -0.0268 | 0.0154 | no | got worse |
| rand8 | scale_param | -844.305 | -844.136 | +0.1693 | 0.0820 | yes |  |
| rand9 | scale_param | -844.136 | -844.262 | -0.1254 | 0.0582 | no | got worse |
| rand10 | scale_param | -844.136 | -844.003 | +0.1332 | 0.0462 | yes |  |
| rand11 | scale_param | -844.003 | -843.998 | +0.0046 | 0.0022 | yes |  |
| rand12 | scale_param | -843.998 | -844.028 | -0.0297 | 0.0159 | no | got worse |
| rand13 | scale_param | -843.998 | -843.357 | +0.6418 | 0.2499 | yes |  |
| rand14 | scale_param | -843.357 | -843.546 | -0.1892 | 0.0901 | no | got worse |
| rand15 | scale_param | -843.357 | -843.307 | +0.0495 | 0.0297 | yes |  |
| rand16 | scale_param | -843.307 | -843.360 | -0.0527 | 0.0280 | no | got worse |
| rand17 | scale_param | -843.307 | -866.628 | -23.3211 | 7.8033 | no | got worse |
| rand18 | scale_param | -843.307 | -843.187 | +0.1204 | 0.0697 | yes |  |
| rand19 | scale_param | -843.187 | -843.217 | -0.0301 | 0.0091 | no | got worse |

## edits (outputs/pendulum_suite/edits_run1)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -1021.340 | -974.115 | +47.2251 | 8.7278 | yes |  |
| scale_output:k=1.5 | scale_output | -974.115 | -928.471 | +45.6445 | 7.3172 | yes |  |
| scale_output:k=2.0 | scale_output | -928.471 | -823.587 | +104.8835 | 88.5999 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -823.587 | -221.741 | +601.8461 | 110.9727 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -221.741 | -823.587 | -601.8461 | 110.9727 | no | got worse |

## random (outputs/pendulum_suite/random_run1)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -1021.340 | -1020.881 | +0.4592 | 0.1812 | yes |  |
| rand1 | scale_param | -1020.881 | -663.271 | +357.6104 | 62.3878 | yes |  |
| rand2 | scale_param | -663.271 | -678.071 | -14.8003 | 5.0869 | no | got worse |
| rand3 | scale_param | -663.271 | -649.864 | +13.4069 | 9.1125 | yes |  |
| rand4 | scale_param | -649.864 | -638.232 | +11.6317 | 4.0261 | yes |  |
| rand5 | scale_param | -638.232 | -677.634 | -39.4017 | 12.4185 | no | got worse |
| rand6 | scale_param | -638.232 | -644.885 | -6.6530 | 2.4762 | no | got worse |
| rand7 | scale_param | -638.232 | -645.581 | -7.3492 | 2.5201 | no | got worse |
| rand8 | scale_param | -638.232 | -877.923 | -239.6906 | 17.5560 | no | got worse |
| rand9 | scale_param | -638.232 | -636.543 | +1.6893 | 1.1698 | yes |  |
| rand10 | scale_param | -636.543 | -631.906 | +4.6363 | 2.4416 | yes |  |
| rand11 | scale_param | -631.906 | -624.869 | +7.0372 | 5.3341 | yes |  |
| rand12 | scale_param | -624.869 | -629.627 | -4.7578 | 3.5495 | no | got worse |
| rand13 | scale_param | -624.869 | -624.783 | +0.0862 | 0.3662 | no | gain not larger than noise |
| rand14 | scale_param | -624.869 | -1146.711 | -521.8416 | 16.3792 | no | got worse |
| rand15 | scale_param | -624.869 | -632.574 | -7.7043 | 4.5866 | no | got worse |
| rand16 | scale_param | -624.869 | -630.568 | -5.6990 | 3.8675 | no | got worse |
| rand17 | scale_param | -624.869 | -622.135 | +2.7348 | 1.3550 | yes |  |
| rand18 | scale_param | -622.135 | -622.634 | -0.4995 | 1.6535 | no | got worse |
| rand19 | scale_param | -622.135 | -651.088 | -28.9538 | 10.8169 | no | got worse |

## edits (outputs/pendulum_suite/edits_run2)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| scale_output:k=1.2 | scale_output | -956.100 | -926.473 | +29.6278 | 8.5270 | yes |  |
| scale_output:k=1.5 | scale_output | -926.473 | -868.910 | +57.5626 | 5.2876 | yes |  |
| scale_output:k=2.0 | scale_output | -868.910 | -759.703 | +109.2065 | 38.6729 | yes |  |
| input_affine:scale=[1.0, 1.0, 0.8] | input_affine | -759.703 | -213.695 | +546.0090 | 93.0781 | yes |  |
| input_affine:scale=[1.0, 1.0, 1.25] | input_affine | -213.695 | -759.703 | -546.0090 | 93.0781 | no | got worse |

## random (outputs/pendulum_suite/random_run2)

| id | edit | before | after | gain | 2 SE | kept | why not |
|---|---|---|---|---|---|---|---|
| rand0 | scale_param | -956.100 | -1021.875 | -65.7744 | 6.4166 | no | got worse |
| rand1 | scale_param | -956.100 | -959.640 | -3.5400 | 1.1697 | no | got worse |
| rand2 | scale_param | -956.100 | -956.584 | -0.4834 | 0.1609 | no | got worse |
| rand3 | scale_param | -956.100 | -955.661 | +0.4389 | 0.1782 | yes |  |
| rand4 | scale_param | -955.661 | -1029.795 | -74.1335 | 8.4177 | no | got worse |
| rand5 | scale_param | -955.661 | -951.524 | +4.1374 | 1.3884 | yes |  |
| rand6 | scale_param | -951.524 | -950.072 | +1.4521 | 0.4379 | yes |  |
| rand7 | scale_param | -950.072 | -949.849 | +0.2233 | 0.0857 | yes |  |
| rand8 | scale_param | -949.849 | -949.844 | +0.0041 | 0.0057 | no | gain not larger than noise |
| rand9 | scale_param | -949.849 | -923.208 | +26.6409 | 9.4447 | yes |  |
| rand10 | scale_param | -923.208 | -922.958 | +0.2498 | 0.1812 | yes |  |
| rand11 | scale_param | -922.958 | -922.962 | -0.0043 | 0.0028 | no | got worse |
| rand12 | scale_param | -922.958 | -923.040 | -0.0821 | 0.0408 | no | got worse |
| rand13 | scale_param | -922.958 | -958.723 | -35.7654 | 9.6122 | no | got worse |
| rand14 | scale_param | -922.958 | -926.701 | -3.7431 | 1.5260 | no | got worse |
| rand15 | scale_param | -922.958 | -896.345 | +26.6134 | 4.8813 | yes |  |
| rand16 | scale_param | -896.345 | -896.010 | +0.3347 | 0.1117 | yes |  |
| rand17 | scale_param | -896.010 | -898.400 | -2.3897 | 0.6335 | no | got worse |
| rand18 | scale_param | -896.010 | -867.976 | +28.0343 | 5.0323 | yes |  |
| rand19 | scale_param | -867.976 | -867.973 | +0.0025 | 0.0249 | no | gain not larger than noise |
