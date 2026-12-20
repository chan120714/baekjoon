# [Platinum V] Unfair Game - 33795 

[문제 링크](https://acmicpc.net/problem/33795) 

### 성능 요약

메모리: 13728 KB, 시간: 4097 ms, 언어: Python 3

### 분류

게임 이론

### 제출 일자

2026년 12월 20일 09:03:49

### 문제 설명

<p>Alice and Bob are playing a game on a $1 \times n$ board. On her turn, Alice places a $1 \times a$ tile on the board, while on his turn, Bob places a $1 \times b$ tile. Tiles must be placed on unoccupied cells and cannot overlap. </p>

<p>Whoever cannot make a move loses.</p>

<p>Alice moves first, and to compensate for the advantage of going first, Alice's pieces are larger than Bob's (in other words, $a &gt; b$). Given three integers $a$, and $b$ , $n$, determine who will win the game if both players play optimally.</p>

### 입력 

 <p>The first line contains a single integer $t$ ($1 \le t \le 10^5$) --- the number of test cases.  </p>

<p>Each of the next $t$ lines contains three space-separated integers $a$, $b$, and $n$ ($1 \le b &lt; a \le n \le 10^9$) --- the sizes of the tiles used by Alice and Bob, and the length of the board, respectively.</p>

### 출력 

 <p>For each test case, print "Alice" if Alice wins the game, or "Bob" if Bob wins.</p>

