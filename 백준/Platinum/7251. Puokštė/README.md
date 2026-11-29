# [Platinum V] Puokštė - 7251 

[문제 링크](https://acmicpc.net/problem/7251) 

### 성능 요약

메모리: 98144 KB, 시간: 94 ms, 언어: PyPy3

### 분류

분류 없음

### 제출 일자

2026년 11월 30일 05:29:23

### 문제 설명

<p>Robotas yra pastate, turinčiame N aukštų. Kiekviename aukšte yra po M iš eilės įrengtų kambarių, išdėstytų iš eilės taip, kad visi pastato kambariai sudarytų N × M dydžio stačiakampį. Kai kuriuose kambariuose yra po gėlę. Robotas mokysis surinkti puokštes.</p>

<p>Kai robotas yra kuriame nors kambaryje, jis gali elgtis taip:</p>

<ul>
<li>Jei kambarys nėra pats kairiausias, jis gali pereiti į kairesnį kambarį tame pačiame aukšte.</li>
<li>Jei kambarys nėra pats dešiniausias, jis gali pereiti į dešinesnį kambarį tame pačiame aukšte.</li>
<li>Jei jis nėra apatiniame aukšte, jis gali persikelti į tiesiai po dabartiniu kambariu esantį kambarį vienu aukštu žemiau.</li>
</ul>

<p>Robotas juda tik horizontaliai arba žemyn, bet niekada nekyla aukštyn.</p>

<p>Kai jis įeina į kambarį, kuriame yra gėlė, jis būtinai ją paima ir deda į puokštę.</p>

<p>Visos gėlės yra skirtingos, o taip pat puokštės išvaizda priklauso nuo to, kokia tvarka į ją dedamos gėlės. Dvi puokštės laikomos skirtingomis, jei jas sudaro skirtingos gėlės arba skiriasi gėlių įdėjimo į puokštę tvarka.</p>

<p>Robotas pradeda bet kuriame viršutinio aukšto kambaryje ir baigia bet kuriame apatinio aukšto kambaryje.</p>

<p>Be to, robotas visada pasirenka tokį maršrutą, kad kiekviename aukšte paimtų bent po vieną gėlę.</p>

<p>Nustatykite, kiek yra skirtingų variantų, kokią puokštę robotas gali būti surinkęs pabaigoje. Atsakymą išveskite moduliu 10<sup>9</sup> + 7.</p>

### 입력 

 <p>Pirmoje eilutėje pateikiami skaičiai N ir M.</p>

<p>Tolesnėse N eilučių (viena eilutė aprašo vieną aukštą, pradedant nuo viršutinio) yra po M raidžių, kurių i-oji nurodo, ar i-ajame to aukšto kambaryje iš kairės yra gėlė:</p>

<ul>
<li>O – kambaryje gėlės nėra</li>
<li>X – kambaryje gėlė yra.</li>
</ul>

<p>Garantuojama, kad kiekviename aukšte yra bent po vieną gėlę.</p>

### 출력 

 <p>Išveskite, kiek yra skirtingų puokščių, kurias gali surinkti robotas, moduliu 10<sup>9</sup> + 7.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>17</td><td class="subtask-body"><p>1 ≤ M ≤ 3</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>22</td><td class="subtask-body"><p>N = 1</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>27</td><td class="subtask-body"><p>1 ≤ M ≤ 50</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>34</td><td class="subtask-body"><p>Papildomų ribojimų nėra.</p>
</td></tr></tbody></table></div>

