import json

def save_chunks(chunks,outputfile):
    with open(outputfile,'w',encoding='utf-8') as f:
        json.dump(
            chunks,
            f,
            indent=2,
            ensure_ascii=False
        )