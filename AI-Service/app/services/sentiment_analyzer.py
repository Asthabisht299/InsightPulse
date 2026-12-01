"""Transparent English keyword baseline for development; not a validated AI model."""
import re
POS={"good","great","excellent","love","loved","amazing","friendly","fast","helpful","happy","perfect","wonderful","quality","recommend","easy","best","delicious","quick"}
NEG={"bad","poor","worst","hate","hated","late","slow","broken","damaged","rude","terrible","awful","disappointed","problem","issue","expensive","refund","unhappy","delay"}
TOPICS={"delivery":{"delivery","shipping","arrived","packaging","late"},"staff & service":{"staff","service","support","friendly","rude"},"quality":{"quality","product","broken","damaged"},"pricing":{"price","pricing","expensive","cost","value"},"speed":{"fast","quick","slow","wait","waiting"}}
def analyze_text(text:str)->dict:
    words=re.findall(r"[a-zA-Z']+",text.lower());p=sum(w in POS for w in words);n=sum(w in NEG for w in words);total=p+n
    if not total: sentiment,confidence="neutral",0.45
    elif p==n: sentiment,confidence="neutral",0.55
    elif p>n: sentiment,confidence="positive",min(.95,.58+.12*(p-n))
    else: sentiment,confidence="negative",min(.95,.58+.12*(n-p))
    topics=[k for k,v in TOPICS.items() if any(w in v for w in words)]
    return {"sentiment":sentiment,"confidence":round(confidence,2),"language":"en","topics":topics,"model":"insightpulse-lexicon-baseline"}