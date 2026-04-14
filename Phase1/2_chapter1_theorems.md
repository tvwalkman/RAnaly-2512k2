# 第1章：实数系统与完备性 - 数学定理总结

## 定义 1.1：Dedekind分割

设 $ \mathbb{Q} $ 是有理数集，若存在两个非空子集 $ A, B \subseteq \mathbb{Q} $，满足：

1. $ A \cup B = \mathbb{Q} $
2. $ A \cap B = \emptyset $
3. 对任意 $ a \in A $ 和 $ b \in B $，都有 $ a < b $
4. $ A $ 没有最大元素

则称 $ (A, B) $ 是 $ \mathbb{Q} $ 的一个 Dedekind 分割。

## 定义 1.2：实数

每个 Dedekind 分割 $ (A, B) $ 定义一个实数 $ \alpha $，其中：

1. 若 $ B $ 有最小元素 $ r $，则 $ \alpha = r $（有理数）
2. 若 $ B $ 没有最小元素，则 $ \alpha $ 是一个新的无理数，填补了 $ A $ 和 $ B $ 之间的空隙

所有实数组成的集合记为 $ \mathbb{R} $。

## 定理 1.1：实数的完备性（Dedekind定理）

设 $ (A, B) $ 是 $ \mathbb{R} $ 的一个 Dedekind 分割（即满足上述定义 1.1 的条件，但 $ A, B \subseteq \mathbb{R} $），则存在唯一的实数 $ \alpha \in \mathbb{R} $，使得对任意 $ a \in A $ 和 $ b \in B $，都有 $ a \leq \alpha \leq b $。

## 定理 1.2：确界原理

非空有上界的实数集必有上确界；非空有下界的实数集必有下确界。

## 定义 1.3：上确界与下确界

设 $ S \subseteq \mathbb{R} $ 是非空集合：

1. 若存在实数 $ M $，使得对任意 $ x \in S $，都有 $ x \leq M $，则称 $ M $ 是 $ S $ 的一个上界。
2. 若存在实数 $ m $，使得对任意 $ x \in S $，都有 $ x \geq m $，则称 $ m $ 是 $ S $ 的一个下界。
3. 设 $ M $ 是 $ S $ 的上界，若对任意 $ \varepsilon > 0 $，存在 $ x \in S $ 使得 $ x > M - \varepsilon $，则称 $ M $ 是 $ S $ 的上确界，记为 $ M = \sup S $。
4. 设 $ m $ 是 $ S $ 的下界，若对任意 $ \varepsilon > 0 $，存在 $ x \in S $ 使得 $ x < m + \varepsilon $，则称 $ m $ 是 $ S $ 的下确界，记为 $ m = \inf S $。

## 定理 1.3：单调有界定理

单调递增有上界的数列必有极限；单调递减有下界的数列必有极限。

## 定理 1.4：柯西收敛准则

数列 $ \{ a_n \} $ 收敛的充分必要条件是：对任意 $ \varepsilon > 0 $，存在正整数 $ N $，使得当 $ m, n > N $ 时，恒有 $ |a_m - a_n| < \varepsilon $。

## 推论 1.1：实数集的致密性

有理数集 $ \mathbb{Q} $ 在实数集 $ \mathbb{R} $ 中是稠密的，即对任意实数 $ \alpha $ 和 $ \varepsilon > 0 $，存在有理数 $ r $ 使得 $ |\alpha - r| < \varepsilon $。