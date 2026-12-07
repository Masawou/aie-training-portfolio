import math

doc1 = [0.8, 0.1, 0.2]

doc2 = [0.3, 0.2, 0.6]

doc3 = [0.5, 0.7, 0.1]

query =[1.0, 0.3, 0.9]

def dot_product(A, B):
    total = 0
    for i in range(len(A)):
        total += A[i] * B[i]
    return total

def magnitude(A):
    return math.sqrt(dot_product(A, A))

def cosine_similarity(A, B):
    dot = dot_product(A,B)
    magni = magnitude(A) * magnitude(B)
    cosine = dot / magni
    return cosine

def main():
    result1 = cosine_similarity(query, doc1)
    result2 = cosine_similarity(query, doc2)
    result3 = cosine_similarity(query, doc3)
    print(result1)
    print(result2)
    print(result3)

if __name__ == "__main__":
    main()