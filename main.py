import jieba,csv
from pathlib import Path
KB_PATH = Path(__file__).parent / "knowledge_base.csv"
def load_knowledge(path):
    knowledge = {}
    with open(path, 'r', encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f):
            question = row['问题'].strip()
            answer = row['答案'].strip()
            knowledge[question] = answer
    return knowledge

if __name__ == "__main__":
    knowledge = load_knowledge(KB_PATH)
    print("知识库加载完成，共有 {} 条问答".format(len(knowledge)))
    for question in list(knowledge)[:5]:  # 打印前5条问答
        print("{} -> {}".format(question, knowledge[question]))
            
