---
id: second-order-step-response
title: 二阶系统阶跃响应超调量与峰值时间
course: 自动控制原理
chapter: 时域分析法
tags: [二阶系统, 超调量, 阻尼比]
difficulty: 基础
---

## 识别信号

- 题目给出二阶闭环传递函数，要求求超调量 $\sigma\%$、峰值时间 $t_p$、调节时间 $t_s$；
- 出现阻尼比 $\zeta$ 和无阻尼自然频率 $\omega_n$；
- 问系统是欠阻尼、临界阻尼还是过阻尼。

## 核心公式

- 标准二阶系统闭环传递函数：
  $$\Phi(s)=\frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$$
- 欠阻尼（$0<\zeta<1$）时阻尼振荡频率 $\omega_d=\omega_n\sqrt{1-\zeta^2}$；
- 超调量（只与 $\zeta$ 有关）：
  $$\sigma\%=e^{-\pi\zeta/\sqrt{1-\zeta^2}}\times100\%$$
- 峰值时间：
  $$t_p=\frac{\pi}{\omega_d}=\frac{\pi}{\omega_n\sqrt{1-\zeta^2}}$$
- 调节时间近似（5% 误差带 $t_s\approx\dfrac{3}{\zeta\omega_n}$，2% 误差带 $t_s\approx\dfrac{4}{\zeta\omega_n}$）。

## 解题步骤

1. 把闭环传递函数化成标准形式，对照系数读出 $\omega_n$ 和 $\zeta$（先由常数项得 $\omega_n$，再由一次项系数 $2\zeta\omega_n$ 解 $\zeta$）；
2. 判断阻尼状态，$\zeta\ge1$ 时无超调，不套用超调公式；
3. 代入公式算 $\sigma\%$、$t_p$、$t_s$；
4. 验证：$\zeta$ 越大超调越小；$\omega_n$ 越大响应越快；数值量级合理。

## 易错点

- 把分母一次项系数直接当 $\zeta$，忘记它是 $2\zeta\omega_n$；
- 超调量公式中根号内写成 $1+\zeta^2$；
- 峰值时间分母用 $\omega_n$ 而不是 $\omega_d$；
- 调节时间不注明误差带（2% 还是 5%），两种口径差一截。

## 例题

二阶系统 $\zeta=0.5$、$\omega_n=4\text{ rad/s}$，求单位阶跃响应的超调量和峰值时间。

## 答案

$\zeta=0.5$ 为欠阻尼，阻尼振荡频率

$$\omega_d=\omega_n\sqrt{1-\zeta^2}=4\times\sqrt{1-0.25}=4\times0.866\approx3.46\text{ rad/s}$$

超调量：

$$\sigma\%=e^{-\pi\times0.5/\sqrt{1-0.5^2}}\times100\%=e^{-1.814}\times100\%\approx16.3\%$$

峰值时间：

$$t_p=\frac{\pi}{\omega_d}=\frac{\pi}{3.46}\approx0.907\text{s}$$

验证：$\zeta=0.5$ 是教材常用值，对应超调量约 16.3%，与经验数值一致。
