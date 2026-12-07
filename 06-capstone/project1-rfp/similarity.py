import math  # magnitude()の平方根計算に使う

def dot_product(A, B):
    # AとBの同じ位置同士を掛けて、全部足す(内積)
    total = 0
    for i in range(len(A)):  # 0からA(=Bと同じ長さ)の要素数-1まで、位置を1つずつ進める
        total += A[i] * B[i]  # 同じ位置の値同士を掛けて合計に加算
    return total

def magnitude(A):
    # ベクトルの大きさ = 自分自身との内積(=各要素の2乗の合計)の平方根
    return math.sqrt(dot_product(A, A))

def cosine_similarity(A, B):
    # コサイン類似度 = AとBの内積 / (Aの大きさ × Bの大きさ)
    dot = dot_product(A, B)
    magni = magnitude(A) * magnitude(B)
    cosine = dot / magni  # 1に近いほど意味が近い、0や負に近いほど遠い
    return cosine
