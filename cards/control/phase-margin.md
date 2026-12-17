---
id: phase-margin
title: 截止频率与相位裕度计算
course: 自动控制原理
chapter: 频域分析法
tags: [相位裕度, 截止频率, 伯德图]
difficulty: 进阶
---

## 识别信号

- 题目给出开环传递函数，要求求截止频率 $\omega_c$ 和相位裕度 $\gamma$；
- 要求用频域法判断稳定性或比较稳定裕度；
- 出现伯德图、幅频特性过 0dB 的频率。

## 核心公式

- 截止频率 $\omega_c$：开环幅频特性 $|G(j\omega_c)|=1$（即 0dB）处的频率；
- 相位裕度：
  $$\gamma=180^\circ+\angle G(j\omega_c)$$
- 典型环节相角：积分环节 $-90^\circ$；惯性环节 $1/(Ts+1)$ 为 $-\arctan(T\omega)$；一阶微分环节为 $+\arctan(T\omega)$；
- $\gamma>0$ 系统稳定（最小相位系统），工程上一般希望 $\gamma$ 在 $30^\circ\sim60^\circ$。

## 解题步骤

1. 写出幅频特性 $|G(j\omega)|$，令其等于 1 解出 $\omega_c$（方程化为关于 $\omega^2$ 的多项式求解）；
2. 写出相频特性 $\angle G(j\omega)$，把 $\omega_c$ 代入；
3. 由 $\gamma=180^\circ+\angle G(j\omega_c)$ 得相位裕度；
4. 验证：把 $\omega_c$ 代回幅频特性确认等于 1；$\gamma$ 符号与稳定性结论一致。

## 易错点

- 把相位穿越频率（相角 $-180^\circ$ 处）和截止频率（幅值 1 处）混淆；
- 相角计算漏掉积分环节的 $-90^\circ$；
- $\arctan$ 算出弧度却当角度用；
- 幅频方程开方时取了负根，频率应取正值。

## 例题

单位负反馈系统开环传递函数 $G(s)=\dfrac{10}{s(s+1)}$，求截止频率 $\omega_c$ 和相位裕度 $\gamma$。

## 答案

幅频特性：

$$|G(j\omega)|=\frac{10}{\omega\sqrt{\omega^2+1}}=1\ \Rightarrow\ \omega^2(\omega^2+1)=100$$

令 $x=\omega^2$，$x^2+x-100=0$，取正根 $x=\dfrac{-1+\sqrt{401}}{2}\approx9.51$，得

$$\omega_c=\sqrt{9.51}\approx3.08\text{ rad/s}$$

相频特性 $\angle G(j\omega)=-90^\circ-\arctan\omega$，代入 $\omega_c$：

$$\angle G(j\omega_c)=-90^\circ-\arctan 3.08\approx-90^\circ-72.0^\circ=-162.0^\circ$$

$$\gamma=180^\circ-162.0^\circ\approx18^\circ$$

$\gamma>0$，系统稳定，但裕度偏小（小于工程常用的 $30^\circ$），动态过程振荡会比较明显。验证：$\omega_c=3.08$ 代回幅频，$10/(3.08\times\sqrt{3.08^2+1})\approx10/9.98\approx1$，正确。
