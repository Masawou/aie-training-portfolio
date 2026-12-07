

junos = ["Juniper MX seriesのプロジェクトコードネームは車種の名前となっています。", "CybertruckはMXの最新機種です。","MXのカスタムASICはtrioとよばれています"]

def search(word,junos):
    search_list = []
    for x in junos:
       if word in x:
           search_list.append(x)
           
    print(search_list)

search("MX", junos)
