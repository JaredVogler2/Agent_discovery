# B1 · What the mask determines

Take a length-$N$ sequence of frequency readings $x$ with common mean and covariance $\sigma^2 I$, $\sigma^2>0$, **conditional on the mask**. Independence of the mask from white noise suffices. Fix averaging factor $m\ge1$. Let $h$ equal $-1$ for indices $0,\ldots,m-1$, $+1$ for $m,\ldots,2m-1$ and zero elsewhere. The complete overlapping Allan variance is

$$V(x)=\frac{1}{2m^2 L}\sum_{s}\left(\sum_i h_{i-s} x_i\right)^2.$$

Ordinary records have $L=N-2m+1$ starts from 0 through $N-2m$. For a circular record use $L=N$, modulo indexing and $N>4m$. In either case $E V(x)=\sigma^2/m$ because each row sums to zero with squared norm $2m$.

Let $D$ be the set of $G$ missing indices, none adjacent, and both neighbors available for every gap. For ordinary records first require every gap in $[2m-1,N-2m]$. Let $P$ count unordered gaps exactly two samples apart, including wraparound for circular records. Fill each missing sample by averaging the two neighboring frequencies to obtain $y$. Then

$$\frac{E V(y)}{E V(x)}=1+\frac{(3m-6)G+\mathbf 1_{m\ge2}(m-3)P}{2m L}.$$

This is a ratio of expectations, with no analogous assertion about the expected ratio, Allan deviation or the variance of the estimator.

## Proof and exact boundary extension

Write $a_s$ for the coefficient vector of start $s$, i.e. $a_s(i)=h_{i-s}$. Put $q_i=(e_{i-1}+e_{i+1})/2-e_i$, where $e_i$ denotes a coordinate unit vector. The new coefficient vector is $a_s+\sum_{i\in D}a_s(i)q_i$, also zero-sum. Each $q_i$ has squared norm $3/2$. Among distinct allowed pairs, only separation two gives a nonzero inner product, $1/4$, from the shared observed neighbor. Thus for **any** allowed gap locations, including near the ends, replace the numerator of the correction fraction by

$$\sum_s\left[\sum_{i\in D}\left(a_s(i)[a_s(i-1)+a_s(i+1)]-\tfrac12a_s(i)^2\right)+\tfrac12\sum_{\{i,j\}\subset D,\ d(i,j)=2}a_s(i)a_s(j)\right].$$

This follows directly by expanding squared norms and subtracting the complete squared norms. For interior gaps all starts contributing a nonzero coefficient at a gap are included. The corresponding sums of products reduce to $R(k)=\sum_j h_j h_{j+k}$ with zero extension. Circular indexing gives the same sums since the filter cannot overlap its periodic copies at these lags. Counting same-sign and opposite-sign products gives $R(0)=2m$, $R(1)=2m-3$ and $R(2)=2m-6$ for $m\ge2$, with $R(2)=0$ at $m=1$. A single gap contributes $2R(1)-R(0)/2=3m-6$ and each pair contributes $R(2)/2$, proving the claim.

## Consequences and checks on scope

- At $m=1$ the multiplier is $1-3G/(2L)$. At $m=2$ it is $1-P/(4L)$, so even substantial interpolation can have zero mean bias if no gaps share an observed neighbor. At $m=3$ only the gap count matters. At $m\ge4$ both terms are positive for nonzero counts. Dividing by the stated multiplier corrects the mean under the model.
- The interior restriction matters. At $m=2$ an ordinary record of length at least five with a sole gap at index 1 receives single-gap contributions $-1/2,+1/2$ from starts 0 and 1. At index 2 in a record of length at least six it receives $-1/2,-1/2,+1/2$, leaving a nonzero total even though $P=0$.
- For a stationary correlated countermodel take $x_i=(-1)^i Z$ with a symmetric random sign $Z$ on an even circle. At $m=2$ consecutive two-sample means vanish before filling. A single interpolated gap reverses one sign and produces strictly positive variance. Adding independent white noise yields a nonzero baseline and still breaks unbiasedness.
- The result concerns missing *frequency* readings. Interpolating phase and then differencing produces a different linear operator. Nonisolated gaps, acquisition dead time, nonrandom exclusion of outliers and nonconstant variances also lie outside the claim.

For the protocol's hybrid boundary check with ordinary starts but periodic interpolation, use the boundary sum with $a_s$ zero away from each ordinary window, reading neighbor indices and pair distances modulo $N$. This allows missing endpoints by design.

## Extension after protocol · circular moving-average noise

For $x_t=e_t+b e_{t-1}$ with circular unit white innovations and $N>4m$, $m\ge2$, write $u=1+b^2$ and $v=b$ for the marginal variance and lag-one covariance. Define $T$ as the count of gap pairs separated by three steps, and $R(3)$ by the same filter sum as above. Let $C$ be the covariance matrix. The complete expected energy per start is $H=uR(0)+2vR(1)$. In the norm expansion replace each inner product by the bilinear form with matrix $C$. The convolution $Cq_i$ has coefficients $v/2,u/2-v,v-u,u/2-v,v/2$ about index $i$. Hence the single-gap term from twice the cross product is $2[(v-u)R(0)+(u-2v)R(1)+vR(2)]$. Add $(3u/2-2v)R(0)$ from the square. Products $q_i^T C q_j$ at distances two and three are $u/4-v$ and $v/4$ respectively, and vanish at larger distances. The resulting ratio is

$$1+\frac{G[(3m-6)u+2v(R(2)-2R(1))]+2P(u/4-v)R(2)+TvR(3)/2}{NH}.$$

For $m\ge2$, $R(2)-2R(1)=-2m$. Thus correlation can break the cancellation at $m=2$ even for an isolated single gap. The registered sensitivity masks have $T=0$, so their results alone cannot check the last term.
