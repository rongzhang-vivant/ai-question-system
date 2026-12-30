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

#添加人工智能专业词
CUSTOM_WORDS = [
    "人工智能", "机器学习", "深度学习", "监督学习", "无监督学习",
    "强化学习", "神经网络", "卷积神经网络", "循环神经网络", "自然语言处理",
    "计算机视觉", "推荐系统", "大语言模型", "训练集", "验证集", "测试集",
    "过拟合", "欠拟合", "梯度下降", "激活函数", "损失函数", "正则化",
    "迁移学习", "生成对抗网络", "注意力机制", "自注意力机制",
    "Transformer模型", "BERT模型", "GPT模型"
]
for word in CUSTOM_WORDS:
    jieba.add_word(word)
# 常用没有区分度的词汇
COMMON_WORDS = {
    "的", "了", "在", "是", "有", "和", "与", "或", "但", "而",
    "因为", "所以", "如果", "那么", "即使", "虽然", "但是","什么","怎么","为什么","如何",
    "吗", "呢", "请问", "里", "中", "我"}

#返回关键词集合
def extract_keywords(text):
    words = jieba.cut(text.lower())
    keywords = {word for word in words if word not in COMMON_WORDS and word.isalnum()}
    return keywords
# 每个问题建立关键词
def build_question_keywords(knowledge):
    return {question: extract_keywords(question) for question in knowledge}
#匹配函数
def match_question(user_question, question_keywords,keyword_index):
    user_keywords = extract_keywords(user_question)
    candidate_questions = set()
    for keyword in user_keywords:
        if keyword in keyword_index:
            candidate_questions.update(keyword_index[keyword])
    best_match = None
    max_overlap = 0
    for question, keywords in question_keywords.items():
        if question not in candidate_questions:
            continue
        overlap = len(user_keywords & keywords)
        if overlap > max_overlap:
            max_overlap = overlap
            best_match = question
    return best_match
#建立索引
def build_keyword_index(question_keywords):
    keyword_index = {}
    for question, keywords in question_keywords.items():
        for keyword in keywords:
            keyword_index.setdefault(keyword, set()).add(question)
    return keyword_index

if __name__ == "__main__":
    knowledge = load_knowledge(KB_PATH)
    print("知识库加载完成，共有 {} 条问答".format(len(knowledge)))
    for question in list(knowledge)[:5]:  # 打印前5条问答
        print("{} -> {}".format(question, knowledge[question]))
    question_keywords = build_question_keywords(knowledge)
    #将所有问题的关键词放入一个集合
    all_keywords = set().union(*question_keywords.values())
    print("所有关键词: {}".format(all_keywords))
    #测试匹配函数
    test_question = "什么是人工智能？"
    matched_question = match_question(test_question, question_keywords, build_keyword_index(question_keywords))
    print("用户问题: {}".format(test_question))
    if matched_question:
        print("匹配到的问题: {}".format(matched_question))
        print("匹配到的答案: {}".format(knowledge[matched_question]))
    else:
        print("抱歉，未找到相关答案…请尝试其他问题。")
    
    