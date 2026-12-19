# [Platinum V] Harmonious Matrices - 4147 

[문제 링크](https://acmicpc.net/problem/4147) 

### 성능 요약

메모리: 99176 KB, 시간: 125 ms, 언어: PyPy3

### 분류

해 구성하기, 가우스 소거법, 선형대수학, 수학

### 제출 일자

2026년 12월 20일 08:23:29

### 문제 설명

<p>Call an <em>m</em> × <em>n</em> matrix of bits "harmonious" if every cell in it has an even number of 1 bits as neighbors. A cell is a neighbor of itself, and also to the cells above, below, left, and right (if they exist). So the number of neighbors of a cell is at most five, but could be less, depending on where it is. The following is an harmonious 4 × 4 square of bits:</p>

<pre>0 1 0 0
1 1 1 0
0 0 0 1
1 1 0 1
</pre>

<p>The task is to write a program which takes as input <em>m</em> and <em>n</em>, and produces an harmonious matrix of <em>m</em> rows and <em>n</em> columns of bits. The solution should avoid the all-zero matrix (if possible).</p>

### 입력 

 <p>The input will begin with a number <em>Z ≤ 40</em> on a line by itself. This is followed by <em>Z</em> lines, each of which contains two space-separated positive integers <em>m</em> and <em>n</em>, each of which will be at most 40.</p>

### 출력 

 <p>For each input instance, the output will be an <em>m</em> × <em>n</em> harmonious matrix of 0s and 1s. The matrix should be non-zero if possible.</p>

