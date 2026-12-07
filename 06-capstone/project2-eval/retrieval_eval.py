import sys
sys.path.append("../project1-rfp")

from pipeline import testlist
from search_embed import embed_corpus, query_topk
from retrieval_ground_truth import recall_test

corpus_embeddings = embed_corpus(testlist)
for requirement in recall_test:
    result = query_topk(requirement, corpus_embeddings, testlist, 5)
    count = 0
    newresultlist=[]
    for item in result:
        text = item[1]
        newresultlist.append(text)
    for x in recall_test[requirement]:
        if x in newresultlist:
            count = count + 1
    percentage = count/len(recall_test[requirement])
    percentage_all = count/len(newresultlist)
    print('recall: ', requirement, ": ", percentage)
    print('precision: ', requirement, ": ", percentage_all)
