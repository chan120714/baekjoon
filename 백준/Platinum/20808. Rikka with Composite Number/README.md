# [Platinum V] Rikka with Composite Number - 20808 

[문제 링크](https://acmicpc.net/problem/20808) 

### 성능 요약

메모리: 98144 KB, 시간: 95 ms, 언어: PyPy3

### 분류

애드 혹, 수학, 모듈로 곱셈 역원, 정수론, 에라토스테네스의 체, 소수 판정, 확률론, 재귀

### 제출 일자

2026년 12월 11일 18:37:03

### 문제 설명

<p>Rikka is a professional problem setter. Today, she is going to generate test cases for a problem about Composite Number.</p>

<p>To randomly generate composite numbers, Rikka starts from a non-empty subset $D$ of digits $\{1,2,\dots, 9\}$ and integer $c = 0$, and then generates in turns. In each turn:</p>

<ol>
<li>Rikka selects a digit $d$ from $D$ uniformly at random, and then changes $c$ to $c \times 10 + d$;</li>
<li>If $c$ has already been a composite integer, Rikka takes $c$ as the result. Otherwise, Rikka returns to Step $1$ and starts a new turn.</li>
</ol>

<p>The time cost of a generator is crucial. Therefore, Rikka wants you to calculate the expected number of the turns used by the generator to generate a composite number.</p>

<p>A positive integer $n$ is a composite integer if and only if there exists an integer $k \in [2, n - 1]$ satisfying $k$ is a factor of $n$.</p>

### 입력 

 <p>The first line contains a $01$-string of length $9$. The $i$-th character is $1$ if and only if digit $i$ is inside $D$.</p>

<p>The input guarantees that $D$ is not empty.</p>

### 출력 

 <p>Output a single integer, representing the expected number of turns.</p>

<p>The answer is guaranteed to be a rational number. You are required to output the answer module $998244353$. Formally, if the simplest fraction representation of the answer is $\frac{x}{y}$, you need to output $x \times y^{998244351} \text{ mod } 998244353$.</p>

