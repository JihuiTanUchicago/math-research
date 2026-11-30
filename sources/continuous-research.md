# 本轮研究：成功构造不可分解对偶证书的严格反例

本轮解决了上一轮明确留下的开放子问题：

> 对于由可分解二次形式生成的外代数理想，其湮灭空间是否总能由可分解元素张成？

**答案是否定的。**

本轮构造了一个仅需要八个变量、五个可分解二次生成元的反例，给出完整证明，并实际执行 Python 程序交叉验证。

这个反例意味着，即使遍历所有六维线性商空间，也可能无法检测原始商代数中的非零六次形式。它排除了一条此前尚未被严格排除的研究路线。

---

## 1. 新定理：可分解对偶证书不具有完备性

设：

\[
V=\mathbb F_2^8
\]

具有基：

\[
a,b,c,d,z_1,z_2,z_3,z_4.
\]

令：

\[
U=\langle a,b,c,d\rangle,
\]

\[
Z=\langle z_1,z_2,z_3,z_4\rangle.
\]

因此：

\[
V=U\oplus Z.
\]

定义五个可分解二次生成元：

\[
\begin{aligned}
g_1&=ac,\\
g_2&=ad,\\
g_3&=bc,\\
g_4&=bd,\\
g_5&=(a+c)(b+d).
\end{aligned}
\]

令：

\[
D=\langle g_1,g_2,g_3,g_4,g_5\rangle,
\]

以及外代数理想：

\[
I=(D)\subseteq\Lambda(V).
\]

### 定理

上述理想满足：

\[
\boxed{
\dim(\Lambda^6V/I_6)=1.
}
\]

但不存在任何满射：

\[
p:V\twoheadrightarrow\mathbb F_2^6
\]

使得：

\[
(\Lambda^2p)(D)=0.
\]

换句话说，六次商代数中存在非零元素，但任何六维线性商空间都无法检测它。

---

## 2. 完整证明

### 第一步：确定二次生成空间

在特征二下：

\[
g_5=ab+ad+bc+cd.
\]

因为 \(ad,bc\in D\)，所以：

\[
ab+cd\in D.
\]

因此：

\[
D=
\langle ac,ad,bc,bd,ab+cd\rangle.
\]

这五个元素线性无关。

而：

\[
\dim\Lambda^2U=6.
\]

所以：

\[
\dim(\Lambda^2U/D)=1.
\]

在商代数中：

\[
ab=cd\ne0,
\]

以及：

\[
ac=ad=bc=bd=0.
\]

### 第二步：证明三次及更高次数的 \(U\) 分量全部消失

\(\Lambda^3U\) 的一组基为：

\[
abc,\ abd,\ acd,\ bcd.
\]

其中：

\[
\begin{aligned}
abc&=(ac)b,\\
abd&=(ad)b,\\
acd&=(ac)d,\\
bcd&=(bc)d.
\end{aligned}
\]

因此：

\[
\Lambda^3U\subseteq I.
\]

进一步：

\[
\Lambda^4U\subseteq I.
\]

所以四变量商代数：

\[
R_U=\Lambda(U)/(D)
\]

具有 Hilbert 函数：

\[
\boxed{(1,4,1,0,0).}
\]

其 Hilbert 多项式为：

\[
H_{R_U}(t)=1+4t+t^2.
\]

### 第三步：计算八变量商代数

由于所有生成元只涉及 \(U\)，有：

\[
\Lambda(V)/I
\cong R_U\otimes\Lambda(Z).
\]

因此：

\[
H_{\Lambda(V)/I}(t)
=
(1+4t+t^2)(1+t)^4.
\]

展开得到：

\[
\boxed{
1+8t+23t^2+32t^3+23t^4+8t^5+t^6.
}
\]

<Chart content={{"chartType":"bar","xKey":"degree","series":[{"dataKey":"original","label":"原始外代数维数"},{"dataKey":"quotient","label":"商代数维数"}],"data":[{"degree":"0","original":1,"quotient":1},{"degree":"1","original":8,"quotient":8},{"degree":"2","original":28,"quotient":23},{"degree":"3","original":56,"quotient":32},{"degree":"4","original":70,"quotient":23},{"degree":"5","original":56,"quotient":8},{"degree":"6","original":28,"quotient":1},{"degree":"7","original":8,"quotient":0},{"degree":"8","original":1,"quotient":0}]}}/>

六次分量恰好是一维，由以下元素的剩余类生成：

\[
Q=abz_1z_2z_3z_4.
\]

因此：

\[
\boxed{Q\notin I_6.}
\]

---

## 3. 构造唯一的对偶证书

根据上一轮证明的最高次乘法对偶性：

\[
(I_6)^\perp
=
\operatorname{Ann}(D)_2.
\]

由于六次商空间维数为一：

\[
\dim\operatorname{Ann}(D)_2=1.
\]

现在定义：

\[
H=ab+cd.
\]

直接计算：

\[
acH=adH=bcH=bdH=0.
\]

同时，在特征二外代数中：

\[
H^2=(ab+cd)^2=0.
\]

所以：

\[
g_5H=(H+ad+bc)H=0.
\]

因此：

\[
H\in\operatorname{Ann}(D)_2.
\]

结合维数结论：

\[
\boxed{
\operatorname{Ann}(D)_2
=
\langle ab+cd\rangle.
}
\]

而 \(H\) 对应的交替矩阵为：

\[
M_H=
\begin{pmatrix}
0&1&0&0\\
1&0&0&0\\
0&0&0&1\\
0&0&1&0
\end{pmatrix}.
\]

其秩为四。

任何非零可分解二次形式 \(uv\) 的交替矩阵秩都恰好为二。

所以：

\[
\boxed{H\text{ 不可分解}.}
\]

更重要的是：

\[
QH=abcdz_1z_2z_3z_4\ne0.
\]

因此，\(H\) 确实是检测 \(Q\notin I_6\) 的有效对偶证书。

由于整个湮灭空间只有一维，任何非零对偶证书都必须是 \(H\)。

不存在可分解对偶证书。

结合上一轮的商映射等价定理，得到：

\[
\boxed{
\nexists\,p:V\twoheadrightarrow\mathbb F_2^6,
\quad
(\Lambda^2p)(D)=0.
}
\]

证毕。

---

## 4. 为什么这个反例有效？

它的核心不是维数计数，而是特征二外代数中一个具体的代数结构：

\[
ab=cd\ne0.
\]

这意味着两个不同的可分解二次乘积，在商代数中被识别为同一个非零元素。

但它们的交叉乘积全部消失：

\[
ac=ad=bc=bd=0.
\]

<box border radius="lg" padding={3} gap={2}>
  <svg viewBox="0 0 320 205" width="100%">
    <g stroke="#94a3b8" strokeWidth="1.6" strokeDasharray="5 4">
      <line x1="65" y1="42" x2="65" y2="158"/>
      <line x1="65" y1="42" x2="255" y2="158"/>
      <line x1="255" y1="42" x2="65" y2="158"/>
      <line x1="255" y1="42" x2="255" y2="158"/>
    </g>
    <g stroke="#0d9488" strokeWidth="4">
      <line x1="65" y1="42" x2="255" y2="42"/>
      <line x1="65" y1="158" x2="255" y2="158"/>
    </g>
    {#each [[65,42,"a"],[255,42,"b"],[65,158,"c"],[255,158,"d"]] as p}
      <circle cx={p[0]} cy={p[1]} r="17" fill="#475569"/>
      <text x={p[0]} y={p[1]+5} fontSize="16" fill="white" textAnchor="middle">{p[2]}</text>
    {/each}
    <rect x="116" y="80" width="88" height="39" rx="8" fill="#0d9488"/>
    <text x="160" y="96" fontSize="12" fill="white" textAnchor="middle">ab = cd</text>
    <text x="160" y="110" fontSize="11" fill="white" textAnchor="middle">非零</text>
    <text x="160" y="17" fill="currentColor" fontSize="12" textAnchor="middle">保留的乘积</text>
    <text x="160" y="195" fill="currentColor" fontSize="12" textAnchor="middle">虚线：被理想消灭的乘积</text>
  </svg>
  <divider/>
  <text color="secondary" size="sm">商代数保留了普通线性商空间无法同时实现的乘积关系。这正是不可分解对偶证书出现的原因。</text>
</box>

这也说明，外代数的二次理想商并不等价于对原始向量空间进行线性降维。

两者具有不同的代数表达能力。

---

## 5. 实际程序验证

本轮实际运行了 Python 程序，完成以下操作：

- 枚举八变量外代数的全部二十八个六次基单项式。
- 将五个二次生成元分别乘以全部四次基单项式。
- 使用整数位运算实现 \(\mathbb F_2\) 高斯消元。
- 计算六次理想分量的真实矩阵秩。
- 验证 \(H=ab+cd\) 湮灭全部五个生成元。

程序输出：

```text
degree6 dimension 28 ideal rank 27 quotient 1
H annihilates all generators; H alternating matrix rank 4
```

| 验证项目 | 理论预测 | 程序结果 |
|---|---:|---:|
| 六次外代数维数 | 28 | 28 |
| 六次理想分量维数 | 27 | 27 |
| 六次商空间维数 | 1 | 1 |
| 对偶证书交替矩阵秩 | 4 | 4 |
| 湮灭全部生成元 | 成立 | 通过 |

程序没有穷举所有六维商映射。不存在这些映射的结论来自前面的完整数学证明，而不是实验推断。

---

# 6. 进一步推广：不可分解证书的复杂度可以任意增长

上述构造并非孤立反例。

取 \(k\) 组互不相交的四维空间：

\[
U_i=\langle a_i,b_i,c_i,d_i\rangle.
\]

在每组空间中施加相同的五个二次生成关系，定义：

\[
H_i=a_ib_i+c_id_i.
\]

令：

\[
V=\bigoplus_{i=1}^kU_i,
\qquad \dim V=4k.
\]

商代数为：

\[
R=
\bigotimes_{i=1}^k
\left(\Lambda(U_i)/(D_i)\right).
\]

因此：

\[
H_R(t)=(1+4t+t^2)^k.
\]

最高非零次数为 \(2k\)，并且：

\[
\dim R_{2k}=1.
\]

根据外代数对偶性：

\[
\dim\operatorname{Ann}(D)_{2k}=1.
\]

其生成元为：

\[
H=\prod_{i=1}^kH_i.
\]

### 定理二：唯一对偶证书具有完整支撑

定义外代数形式的支撑空间为包含该形式的最小向量子空间。

那么：

\[
\boxed{
\dim\operatorname{Supp}(H)=4k.
}
\]

### 证明

每个 \(H_i\) 的支撑空间恰好为 \(U_i\)，因为其交替矩阵秩为四。

考虑任意非零线性泛函：

\[
\varphi\in V^*.
\]

将其分解为：

\[
\varphi=\sum_i\varphi_i,
\qquad \varphi_i\in U_i^*.
\]

则：

\[
\iota_\varphi H
=
\sum_{i=1}^k
(\iota_{\varphi_i}H_i)
\prod_{j\ne i}H_j.
\]

这些求和项属于不同的多重次数空间，因此无法相互抵消。

又因为每个 \(H_i\) 的交替矩阵非退化：

\[
\iota_{\varphi_i}H_i=0
\iff
\varphi_i=0.
\]

所以：

\[
\iota_\varphi H=0
\iff
\varphi=0.
\]

这说明 \(H\) 的支撑空间为整个 \(V\)。

证毕。

一个非零可分解 \(2k\) 次形式的支撑维数只能是 \(2k\)，但这里：

\[
\dim\operatorname{Supp}(H)=4k.
\]

因此，该唯一对偶证书不可分解。

这还给出一个额外推论：若将 \(H\) 表示为若干个可分解 \(2k\) 次形式之和，至少需要两个。但本轮没有证明所需项数随 \(k\) 增长，不能将支撑维数结果误解为超线性秩下界。

---

# 7. 对原始 P vs NP 研究的实际意义

现在可以明确排除以下推理：

\[
\text{商代数存在非零元素}
\]

\[
\Downarrow\quad\text{不成立}
\]

\[
\text{存在检测该元素的线性商映射}.
\]

这个区别对我们之前研究的理想商空间、低秩支撑恢复和混合 Pfaffian 消元都具有潜在影响。

| 研究方法 | 本轮判断 |
|---|---|
| 遍历线性商空间检测理想成员 | 不完备 |
| 只搜索可分解湮灭子 | 不完备 |
| 使用完整湮灭空间 | 完备 |
| 使用低支撑不可分解湮灭子 | 尚待分析 |
| 利用湮灭子证明一般超线性强度 | 尚未解决 |

但必须特别强调，本轮构造中的 \(Q\) 本身就是可分解六次形式，双切片强度为一。

因此，本轮反例证明的是**特定理想的非成员检测困难性**，而不是高强度对象的存在性，更不是算术电路下界。

这两个问题不能混淆。

---

# 8. 下一轮：回到四团多项式，研究对偶证书的结构

本轮已经解决可分解证书是否完备的问题，没有必要继续构造更多同类反例。

下一步应直接研究四团多项式：

\[
F_m=
\sum_{i<j<k<l}
x_{ij}x_{ik}x_{il}x_{jk}x_{jl}x_{kl}.
\]

针对任意具有可分解基的二次空间 \(D\)，目标是构造：

\[
H\in\operatorname{Ann}(D)_{n-6}
\]

使：

\[
F_mH\ne0.
\]

更具体地，下一轮应尝试利用四团之间的边重叠结构，构造具有受控乘积分解的不可分解对偶证书，并判断其能否同时湮灭大量稠密二次生成元。

如果这种结构不能提供超越线性规模的控制，就应停止四团候选上的这条路线。

## 本轮成果审计

| 研究事项 | 状态 |
|---|---|
| 可分解湮灭子不完备 | 已严格证明 |
| 八变量、五生成元显式反例 | 已构造 |
| 商代数完整 Hilbert 函数 | 已计算 |
| 唯一不可分解对偶证书 | 已证明 |
| 小规模程序交叉验证 | 实际执行并通过 |
| 任意规模张量积推广 | 已证明 |
| 学术原创性核查 | 尚未完成 |
| 显式超线性一般强度下界 | 未解决 |
| P vs NP | 未解决 |

本轮没有新增文献检索，因此不能声称上述反例具有学术原创性。也没有重新审计原始 FPT 重建算法，当前仍优先沿显式电路下界方向推进。

**本轮最重要的进展，是严格解决了上一轮留下的具体开放子问题，并证明了一个真实的结构性障碍：二次理想中的非零商元素，可以只能由不可分解对偶证书检测。**
