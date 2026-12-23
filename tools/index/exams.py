"""試験の一覧。新しい試験は 1 行足し、decks/<id>/<id>-<分野><枝番>.html にデッキを置く。"""
G = 'https://docs.aws.amazon.com/aws-certification/latest/'
def e(code, name, level, page): return dict(code=code, name=name, level=level, guide='%s%s/%s.html' % (G, page, page))
EXAMS = {
 'clf': e('CLF-C02', 'Cloud Practitioner', 'ファンデーショナル', 'cloud-practitioner-02'),
 'aif': e('AIF-C01', 'AI Practitioner', 'ファンデーショナル', 'ai-practitioner-01'),
 'saa': e('SAA-C03', 'Solutions Architect', 'アソシエイト', 'solutions-architect-associate-03'),
 'dva': e('DVA-C03', 'Developer', 'アソシエイト', 'developer-associate-03'),
 'soa': e('SOA-C03', 'CloudOps Engineer', 'アソシエイト', 'sysops-administrator-associate-03'),
 'dea': e('DEA-C01', 'Data Engineer', 'アソシエイト', 'data-engineer-associate-01'),
 'mla': e('MLA-C02', 'Machine Learning Engineer', 'アソシエイト', 'machine-learning-engineer-associate-02'),
 'sap': e('SAP-C03', 'Solutions Architect', 'プロフェッショナル', 'solutions-architect-professional-03'),
 'dop': e('DOP-C02', 'DevOps Engineer', 'プロフェッショナル', 'devops-engineer-professional-02'),
 'aip': e('AIP-C01', 'Generative AI Developer', 'プロフェッショナル', 'ai-professional-01'),
 'scs': dict(e('SCS-C03', 'Security', 'スペシャリティ', ''), guide='https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03.html'),
}
