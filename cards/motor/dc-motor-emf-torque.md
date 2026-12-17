---
id: dc-motor-emf-torque
title: 直流电动机电枢电动势与电磁转矩
course: 电机及拖动
chapter: 直流电动机
tags: [直流电动机, 电枢电动势, 电磁转矩]
difficulty: 基础
---

## 识别信号

- 题目给出电枢电压 $U$、电枢电流 $I_a$、电枢电阻 $R_a$，要求求电枢电动势 $E_a$；
- 给出转速要求求电磁转矩 $T_{em}$ 或电磁功率 $P_{em}$；
- 出现他励直流电动机稳态运行字样。

## 核心公式

- 电压平衡方程（电动机惯例）：
  $$U=E_a+I_aR_a\qquad\Rightarrow\qquad E_a=U-I_aR_a$$
- 电磁功率：
  $$P_{em}=E_aI_a=T_{em}\Omega$$
  其中 $\Omega=2\pi n/60$ 为机械角速度（rad/s），$n$ 单位为 r/min；
- 电磁转矩：
  $$T_{em}=\frac{P_{em}}{\Omega}=\frac{E_aI_a}{\Omega}$$
- $E_a=C_e\Phi n$、$T_{em}=C_T\Phi I_a$，且 $C_T\approx9.55C_e$（国际单位制）。

## 解题步骤

1. 由电压平衡方程求 $E_a=U-I_aR_a$，注意电动机状态 $E_a<U$；
2. 算电磁功率 $P_{em}=E_aI_a$；
3. 把转速换算成角速度 $\Omega=2\pi n/60$；
4. 由 $T_{em}=P_{em}/\Omega$ 得电磁转矩；
5. 验证：$P_{em}$ 小于输入电功率 $UI_a$，差值应为电枢铜耗 $I_a^2R_a$。

## 易错点

- 电压方程符号写反：发电机状态是 $E_a=U+I_aR_a$，电动机状态是 $E_a=U-I_aR_a$；
- 转速不换算直接代入 $T_{em}=P_{em}/n$，量纲错误；
- 把电磁转矩当输出转矩，忘记还要减去空载转矩；
- $C_T$ 与 $C_e$ 混用，差 9.55 倍。

## 例题

他励直流电动机电枢电压 $U=220\text{V}$，电枢电流 $I_a=10\text{A}$，电枢电阻 $R_a=1\Omega$，转速 $n=1500\text{ r/min}$。求电枢电动势和电磁转矩。

## 答案

电枢电动势：

$$E_a=U-I_aR_a=220-10\times1=210\text{V}$$

电磁功率：

$$P_{em}=E_aI_a=210\times10=2100\text{W}$$

角速度 $\Omega=2\pi\times1500/60\approx157.1\text{ rad/s}$，电磁转矩：

$$T_{em}=\frac{P_{em}}{\Omega}=\frac{2100}{157.1}\approx13.4\text{ N·m}$$

验证：输入电功率 $UI_a=2200\text{W}$，电枢铜耗 $I_a^2R_a=100\text{W}$，$2200-100=2100\text{W}=P_{em}$，功率平衡成立。
