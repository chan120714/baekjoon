# [Platinum V] Increasing subsequences - 7761 

[문제 링크](https://acmicpc.net/problem/7761) 

### 성능 요약

메모리: 18592 KB, 시간: 95 ms, 언어: Python 3

### 분류

다이나믹 프로그래밍, 런타임 전의 전처리

### 제출 일자

2026년 12월 20일 04:59:14

### 문제 설명

<p>A sequence p(1), p(2), …, p(N) consisting of numbers 1, 2, … , N is called a permutation if all elements in the sequence are different.</p>

<p>It is said that a permutation p contains increasing subsequence of k elements when there are numbers 1 ≤ i<sub>1</sub> &lt; i<sub>2</sub> &lt; … &lt; i<sub>k</sub> ≤ N such that p(i<sub>1</sub>) &lt; p(i<sub>2</sub>) &lt; … &lt; p(i<sub>k</sub>).</p>

<p>When a permutation p contains an increasing subsequence consisting of B elements and does not contain an increasing subsequence consisting of B+1 elements then the number B is called the degree of increase of this permutation.</p>

<p>You need to write a program which being given a number N calculates the number of permutations whose degree of increase is B. Since the number of such permutations might be quite big, it is necessary to calculate its remainder of integer division by 1 000 000 000.&nbsp;</p>

### 입력 

 <p>The input consists of one line. The line contains two integer numbers N and B (1 ≤ N ≤ 40, 1 ≤ B ≤ 5) separated by one or more spaces.</p>

### 출력 

 <p>The output contains one integer number which is the remainder of integer division by 1 000 000 000 of the number of permutations whose degree of increase is B.&nbsp;</p>

