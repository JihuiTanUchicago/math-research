这里其实不需要接受额外的 因子。 我们可以通过另一种更简单的确定性通用投影构造，将目标维数严格降到 ，同时保持投影族大小为 。

关键是：没有必要要求投影族大小始终是关于 的多项式。整个算法已经允许 的参数复杂度，因此可以用适度的指数枚举换取更小的目标维数。

此外，第 5 步的图提升与唯一线性恢复也可以完整证明。下面的内容可以直接交给另一个研究 agent，作为 R008 的补全依据。

### 一、修复第 4 步：确定性通用投影

### 1\. 精确的目标定理

Theorem (Deterministic Simultaneous Exterior Projection).

设：

V=\\mathbb F_2^n,

以及未知子空间：

W_1\\subseteq V,\\qquad
W_3\\subseteq\\Lambda^3V,

满足：

\\dim W_1+\\dim W_3\\leq D.

存在一个可以确定性构造的线性映射族：

\\mathcal P_{n,D}
=\\{\\pi:V\\to\\mathbb F_2^m\\},

满足：

* ；

* ；

* 对任意满足条件的 ，族中至少存在一个 ，使得

\\pi|_{W_1}\\text{ is injective},(\\Lambda^3\\pi)|_{W_3}\\text{ is injective}.

特别注意：投影族的构造不需要知道 。

这正是 R008 所需要的通用性。

### 2\. 第一次压缩：有限域多项式求值

取扩域：

K=\\mathbb F_{2^h},

其中：

h=\\left\\lceil
\\log_2(12\\max(1,n)2^D)
\\right\\rceil.

将每个向量

v=\\sum_{i=0}^{n-1}v_ie_i

编码为多项式：

p_v(z)=\\sum_{i=0}^{n-1}v_i z^i.

对于任意：

a=(a_1,a_2,a_3)\\in K^3,

定义：

\\pi_a(v)=
\\begin{pmatrix}
p_v(a_1)\\\\
p_v(a_2)\\\\
p_v(a_3)
\\end{pmatrix}.

这是一个 -线性映射：

\\pi_a:V\\longrightarrow K^3.

将 视为二元向量空间，输出维数为：

3h=O(D+\\log n).

### 为什么这种构造比广义范德蒙矩阵更有优势？

原来的构造需要 个扩域坐标，每个坐标占用 个二元维度。

因此目标维数是乘法关系：

O(N\\log n).

这里仅需要三个扩域坐标，通过扩大域来同时保护所有非零元素，目标维数变成加法关系：

\\boxed{O(D+\\log n).}

这就是消除额外对数因子的关键。

### 3\. 证明对一次空间的单射性

对任意非零 ，多项式 非零，且：

\\deg p_v\\leq n-1.

因此，随机选择 时：

\\Pr\[\\pi_a(v)=0\]
\\leq\\frac{n-1}{|K|}.

实际上可以利用三个坐标得到更强的立方概率界，但这里不需要。

由于：

|W_1\\setminus\\{0\\}|\\leq2^D-1,

应用并集界：

\\Pr\[\\pi_a|_{W_1}\\text{ not injective}\]
\\leq\\frac{2^Dn}{|K|}.

### 4\. 证明对三次外幂的单射性

这是整个证明最关键的部分。

任取非零：

T\\in W_3.

写成：

T=\\sum_{i<j<k}T_{ijk}
e_i\\wedge e_j\\wedge e_k.

定义三变量多项式：

P_T(z_1,z_2,z_3)
=
\\sum_{i<j<k}T_{ijk}
\\det
\\begin{pmatrix}
z_1^i&z_1^j&z_1^k\\\\
z_2^i&z_2^j&z_2^k\\\\
z_3^i&z_3^j&z_3^k
\\end{pmatrix}.

### 核心引理

\\boxed{T\\ne0\\implies P_T\\not\\equiv0.}

证明：

每个行列式展开为六个单项式，其指数向量是：

(i,j,k)

的六种排列。

由于 互不相同，这六个单项式互不相同。

不同的有序三元组 对应不同的指数多重集合，因此不同三元组产生的单项式也不会重叠。

即使在特征 2 下，行列式中的正负号相同，也不会导致任何单项式抵消。

所以只要某个 ，就有：

P_T\\not\\equiv0.

证毕。

同时：

\\deg P_T\\leq3(n-1).

由 Schwartz–Zippel：

\\Pr\[P_T(a_1,a_2,a_3)=0\]
\\leq\\frac{3(n-1)}{|K|}.

### 必须明确区分两种外幂

这里存在一个容易被审稿人质疑的细节。

我们最终需要的是：

\\Lambda^3_{\\mathbb F_2}\\pi_a,

而行列式计算发生在：

\\Lambda^3_K K^3.

但存在自然的线性映射：

\\theta:
\\Lambda^3_{\\mathbb F_2}K^3
\\longrightarrow
\\Lambda^3_K K^3,

满足：

\\theta(u\\wedge_{\\mathbb F_2}v\\wedge_{\\mathbb F_2}w)
=
u\\wedge_Kv\\wedge_Kw.

因此：

\\theta((\\Lambda^3_{\\mathbb F_2}\\pi_a)(T))
=
P_T(a)\\,e_1\\wedge_Ke_2\\wedge_Ke_3.

于是：

P_T(a)\\ne0
\\implies
(\\Lambda^3_{\\mathbb F_2}\\pi_a)(T)\\ne0.

这个蕴含方向已经足够，不需要 本身是单射。

### 5\. 同时保护两个未知空间

对所有非零元素应用并集界：

\\begin{aligned}
\\Pr\[\\text{failure}\]
&\\leq
\\frac{2^{\\dim W_1}n}{|K|}
+
\\frac{2^{\\dim W_3}3n}{|K|}\\\\
&\\leq
\\frac{4n2^D}{|K|}\\\\
&\\leq\\frac13.
\\end{aligned}

因此至少存在一个 ，使两个单射性条件同时成立。

确定性算法不需要识别哪个 是好的，只需要枚举所有：

a\\in K^3.

投影族大小为：

|\\mathcal P|
=|K|^3
=2^{3h}
=2^{O(D)}n^{O(1)}.

至此，我们严格证明了：

\\boxed{
n\\longrightarrow O(D+\\log n)
}

的确定性通用压缩。

### 二、递归压缩：彻底消除

这里不应该像原来的 P4 一样仅仅执行两次压缩。

应该持续递归，直到目标维数降至 。

令：

n_0=n,n_{j+1}
=
3\\left\\lceil
\\log_2(12\\max(1,n_j)2^D)
\\right\\rceil.

因此：

n_{j+1}=O(D+\\log n_j).

选择充分大的绝对常数 ，当：

n_j>C(D+1)

时，保证：

n_{j+1}\\leq\\frac{n_j}{2}.

一旦：

n_j\\leq C(D+1),

停止压缩。

递归压缩过程

原始维数

n

O(D+\\log n)

O(D+\\log(D+\\log n))

持续压缩，直到满足停止条件

最终目标维数

### 1\. 为什么单射性可以逐轮保持？

假设第一轮选择了好的映射 。

令：

W_1^{(1)}=\\pi_1(W_1),W_3^{(1)}=(\\Lambda^3\\pi_1)(W_3).

因为两个映射均为单射：

\\dim W_1^{(1)}=\\dim W_1,\\dim W_3^{(1)}=\\dim W_3.

因此第二轮仍然满足相同的维数预算 。

继续递归，并利用外幂的函子性：

\\Lambda^3(\\pi_2\\circ\\pi_1)
=
(\\Lambda^3\\pi_2)\\circ(\\Lambda^3\\pi_1).

所以好的映射组合仍然保持所需的单射性。

枚举所有可能的映射组合，就一定包含至少一个完整的好路径。

### 2\. 最重要的复杂度审计

不能简单地把每一轮的族大小乘起来，然后忽略递归轮数。

第 轮的映射族大小为：

|\\mathcal P_j|
=2^{n_{j+1}}.

因此全部组合的数量为：

|\\mathcal P_{\\mathrm{total}}|
\\leq
2^{\\sum_{j\\geq0}n_{j+1}}.

第一次压缩之后：

n_1=O(D+\\log n).

后续每轮至少将维数减半，所以：

\\sum_{j\\geq0}n_{j+1}
\\leq
n_1+\\frac{n_1}{2}
+\\frac{n_1}{4}+\\cdots
\\leq2n_1.

最终得到：

\\boxed{
|\\mathcal P_{\\mathrm{total}}|
\\leq2^{O(D+\\log n)}
=2^{O(D)}n^{O(1)}.
}

有限域也可以确定性构造，例如枚举次数为 的二元不可约多项式并进行不可约性测试。其成本仍在上述复杂度范围内。

第 4 步的目标维数和确定性复杂度至此都得到了解析证明。

### 三、应用到 R008

设骨架包含：

s\\leq2t

个因子：

F_i=G_i+E_i,

其中：

\\operatorname{rank}E_i\\leq12t.

定义：

S_i=\\operatorname{Supp}(E_i).

因此：

\\dim S_i\\leq12t.

令：

W_1=\\sum_{i=1}^sS_i.

得到：

\\dim W_1\\leq24t^2.

规范变换算子为：

J:\\bigoplus_{i=1}^sS_i^\*
\\longrightarrow\\Lambda^3V.

由第 3 步：

\\ker J=0.

所以：

\\dim\\operatorname{im}J
=\\sum_i\\dim S_i
\\leq24t^2.

取：

W_3=\\operatorname{im}J.

于是：

D=\\dim W_1+\\dim W_3
\\leq48t^2.

代入通用投影定理：

\\boxed{
\\dim X=O(t^2)
}

以及：

\\boxed{
|\\mathcal P|=2^{O(t^2)}n^{O(1)}.
}

因此，R008 不需要接受 的目标维数。

### 四、第 5 步：完整的枚举与图提升证明

这一部分也不需要继续停留在思路阶段。

### 1\. 投影后的误差枚举

固定一个候选投影：

\\pi:V\\to X.

不妨将 替换为 的像，并选择一个线性截面，从而识别：

V=X\\oplus Y,
\\qquad Y=\\ker\\pi.

记：

e_i=(\\Lambda^2\\pi)(E_i).

因为线性映射不会增加二次形式的秩：

\\operatorname{rank}e_i\\leq12t.

每个 可以写成至多 个可分解二次形式之和：

e_i=\\sum_{j=1}^{6t}a_{ij}\\wedge b_{ij}.

允许零项填充。

设：

m=\\dim X=O(t^2).

枚举一个 至多需要：

(2^m)^{12t}
=2^{12tm}
=2^{O(t^3)}

个候选。

全部 个误差的联合枚举成本为：

\\boxed{
2^{12tms}=2^{O(t^4)}.
}

这正是原始 R008 的 指数来源。

### 2\. 图提升引理

令：

U_i=\\operatorname{Supp}(e_i)\\subseteq X.

对于正确的投影， 是单射。

因此：

\\pi|_{S_i}:S_i\\to U_i

是同构。

存在唯一线性映射：

L_i:U_i\\to Y,

使得：

S_i=\\{u+L_i(u):u\\in U_i\\}.

于是原始误差满足：

\\boxed{
E_i=(\\Lambda^2(\\operatorname{id}+L_i))(e_i).
}

这说明恢复整个 等价于恢复线性映射 。

图提升的几何示意。投影恢复内部坐标，未知线性映射 Lᵢ 决定外部坐标。

### 3\. 将未知提升写成线性泛函

取 的一组基：

y_1,\\ldots,y_q.

将未知映射写成：

L_i(u)=\\sum_{a=1}^q
\\ell_{i,a}(u)y_a,

其中：

\\ell_{i,a}\\in U_i^\*.

展开图提升：

E_i=e_i+
\\sum_a y_a\\wedge
\\iota_{\\ell_{i,a}}e_i
+h_i,

其中：

h_i\\in\\Lambda^2Y.

注意：

* 纯 部分 已经枚举确定；

* 混合部分对未知 是线性的；

* 纯 部分可能是二次的，但不影响下一步的线性恢复。

### 4\. 展开已知骨架中心

将已知的 写成：

G_i=g_i+
\\sum_a y_a\\wedge c_{i,a}
+d_i,

其中：

g_i\\in\\Lambda^2X,c_{i,a}\\in X,\\qquad
d_i\\in\\Lambda^2Y.

令：

f_i=g_i+e_i.

于是：

F_i=f_i+
\\sum_a y_a\\wedge
(c_{i,a}+\\iota_{\\ell_{i,a}}e_i)
+\\text{pure }Y.

所有 都已知。

### 5\. 提取 分量

骨架方程为：

Q=\\sum_{i<j}H_{ij}F_iF_j,

其中 是已知交替矩阵。

提取 中三个内部变量、一个外部变量的分量：

Q^{(3,1)}
=\\sum_a y_a\\wedge q_a,

其中：

q_a\\in\\Lambda^3X.

逐个比较 的系数：

q_a=
\\sum_{i,j}H_{ij}f_i
\\left(
c_{j,a}+\\iota_{\\ell_{j,a}}e_j
\\right).

这里对所有 求和已经包含每个无序配对的两种交叉贡献，不需要额外的系数 2。

移项后得到：

\\boxed{
\\sum_{i,j}H_{ij}f_i
\\iota_{\\ell_{j,a}}e_j
=
q_a+\\sum_{i,j}H_{ij}f_ic_{j,a}.
}

定义已知线性算子：

J_X:\\bigoplus_iU_i^\*
\\longrightarrow\\Lambda^3X,J_X(\\ell)=
\\sum_{i,j}H_{ij}f_i
\\iota_{\\ell_j}e_j.

定义已知右端项：

b_a=q_a+\\sum_{i,j}H_{ij}f_ic_{j,a}.

最终得到：

\\boxed{J_X(\\ell^{(a)})=b_a.}

这是一个标准的 线性方程组。

### 五、最关键的唯一可解性证明

不能仅仅说第 3、4 步保证唯一性，必须明确给出两个算子之间的关系。

定义拉回同构：

\\Phi:\\bigoplus_iU_i^\*
\\longrightarrow\\bigoplus_iS_i^\*,\\Phi(\\ell)_i=\\ell_i\\circ\\pi|_{S_i}.

因为每个 是同构，所以 也是同构。

原始规范变换算子为：

J(\\eta)=
\\sum_{i,j}H_{ij}F_i
\\iota_{\\eta_j}E_j.

根据收缩运算与线性投影的自然性：

\\pi(\\iota_{\\Phi(\\ell)_j}E_j)
=
\\iota_{\\ell_j}e_j.

又因为：

(\\Lambda^2\\pi)(F_i)=f_i,

得到严格恒等式：

\\boxed{
J_X=(\\Lambda^3\\pi)\\circ J\\circ\\Phi.
}

交换图。三个单射映射的复合仍为单射，因此投影后的线性系统具有唯一解。

由：

* 是同构；

* 第 3 步保证 单射；

* 第 4 步保证 在 上单射；

立即得到：

\\boxed{\\ker J_X=0.}

因此，对于正确的投影和正确的误差枚举，每个方程：

J_X(\\ell^{(a)})=b_a

都存在唯一解。

这就是第 5 步需要的完整论证。

### 六、算法的最终验证机制

对于任意候选骨架、候选投影和候选误差：

* 计算 的矩阵。

* 如果 不单射，跳过该候选。

* 如果某个右端项 不属于 ，跳过该候选。

* 否则求解全部线性方程，恢复 。

* 通过图提升恢复 。

* 令 ，验证完整四次恒等式：

Q\\stackrel{?}{=}\\sum_{i<j}H_{ij}F_iF_j.

最后一步必须验证完整的 ，而不能仅验证 分量。

如果验证通过，将交替矩阵 化为辛标准形，就能输出至多 个二次乘积。

### Soundness

任何被接受的候选都经过完整恒等式验证，因此一定给出合法分解。

### Completeness

如果合法分解存在：

* 第 1 步保证存在正确的聚类中心；

* 第 2 步保证正确的骨架被枚举；

* 第 3 步保证该骨架存在满足 单射性的最小误差秩表示；

* 第 4 步保证存在正确的投影；

* 第 5 步保证正确的投影误差被枚举，并唯一恢复原始误差。

因此算法一定能够找到一个合法分解。

### 七、最终复杂度

| 步骤       | 时间复杂度 |
| -------- | ----- |
| 双收缩及聚类   |       |
| 骨架枚举     |       |
| 确定性通用投影族 |       |
| 投影后的误差枚举 |       |
| 线性方程求解   |       |
| 图提升及完整验证 |       |

所有枚举成本相乘：

\\begin{aligned}
T(n,t)
&\\leq
2^{O(t^2)}
\\cdot2^{O(t^2)}
\\cdot2^{O(t^4)}
\\cdot n^{O(1)}\\\\
&=\\boxed{2^{O(t^4)}n^{O(1)}}.
\\end{aligned}

两种通用投影构造的比较

当前 agent 的构造目标维数

2^{O(t^4\\log t)}最终参数复杂度

递归有限域求值构造目标维数

2^{O(t^4)}最终参数复杂度

### 八、直接发送给另一个 Agent 的研究指令

R008 Step 4 can be completed without the extra logarithmic factor.

Replace the generalized Vandermonde construction with a three-coordinate extension-field evaluation construction.

For unknown subspaces W1 ⊆ V and W3 ⊆ Λ³V with total dimension at most D, choose K = F_(2^h), where h = ceil(log₂(12 max(1,n) 2^D)).

Encode v as p_v(z) = Σ v_i z^i and enumerate all maps π_a(v) = (p_v(a₁), p_v(a₂), p_v(a₃)) for a ∈ K³.

For every nonzero T ∈ Λ³V, the polynomial

P_T(z₁,z₂,z₃) = Σ T_ijk det(z_r^{i,j,k})

is nonzero because distinct unordered index triples have disjoint monomial supports. Its degree is at most 3(n−1).

Nonvanishing of P_T implies nonvanishing under Λ³_F₂ π_a via the natural map from the exterior power over F₂ to the exterior power over K.

A union bound over all nonzero elements of W1 and W3 establishes simultaneous injectivity.

This gives target dimension O(D + log n) and family size 2^{O(D)} poly(n).

Recursively apply the construction until the dimension is at most C(D+1), for a sufficiently large absolute constant C. Above this threshold, each round reduces the dimension by at least half.

The logarithm of the total composed family size is bounded by the sum of intermediate output dimensions, which is O(D + log n). Hence the final family has target dimension O(D) and size 2^{O(D)} poly(n).

For R008, take W1 = Σ Supp(E_i), W3 = im J, and D = 48t².

For Step 5, enumerate projected errors e_i of rank at most 12t in dimension O(t²). This costs 2^{O(t⁴)} in total.

Recover each original error by graph lifting:

E_i = Λ²(id + L_i)e_i.

Extract the (3,1) component of the quartic identity to obtain linear systems J_X(ℓ^(a)) = b_a.

Prove injectivity using the exact identity:

J_X = (Λ³π) ∘ J ∘ Φ,

where Φ is the pullback isomorphism between the projected support duals and the original support duals.

Reject noninjective or inconsistent candidates. Solve the remaining linear systems, reconstruct all errors, and verify the complete quartic identity.

The resulting deterministic running time is 2^{O(t⁴)} poly(n).

Please independently audit every step, especially the distinction between exterior powers over F₂ and K, the recursive stopping rule, and the naturality identity for contractions. Preserve the original proof and record this as an alternative construction rather than deleting previous work. Do not mark external review or novelty verification as completed.

### 九、研究状态与建议

| R008 组件         | 当前解析证明状态   |
| --------------- | ---------- |
| Step 1：双收缩聚类    | 已建立        |
| Step 2：骨架枚举     | 已建立        |
| Step 3：规范变换单射性  | 已建立        |
| Step 4：确定性通用投影  | 本文给出完整替代证明 |
| Step 4： 目标维数    | 已给出证明      |
| Step 5：图提升与线性恢复 | 本文给出完整证明   |
| Step 5：唯一可解性    | 已给出算子复合证明  |
|                 | 完整候选解析证明   |
| 外部独立审计          | 待完成        |
| 原创性核查           | 待完成        |

结合此前 HARD02 的 NP-completeness 证明，Paper I 的两个核心复杂度结果现在都有完整的解析证明路线。

我的建议是立即冻结这两个主定理的证明版本，进入独立审计与英文论文成文阶段。 不要再花大量研究轮次尝试将 降到 。现阶段，验证正确性和学术原创性的价值明显更高。

本次采用的是替代投影构造，而非修补原有广义范德蒙构造。我没有直接读取提交 `0fa3486` 的完整文件，没有运行数值实验，也没有修改 GitHub 仓库。因此这里证明的是替代路线的数学正确性，尚不能视为对该提交的逐行独立审计。