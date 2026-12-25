"""Refine short labels and compound headings in machine-assisted catalogs."""
import argparse
import json
import os
from pathlib import Path
import re
import unicodedata
_cuda_path = os.environ.get("OW_CUDA_DLLS")
if _cuda_path and os.name == "nt":
    _cuda_handle = os.add_dll_directory(_cuda_path)
import ctranslate2
import sentencepiece as spm
from i18n_source import ROOT, LANGUAGES, source_catalog
from generate_translations import TAGS

# Explicit headline pairs retain the design and natural word order.
HEADLINES = {
    "ar": ("اكتب", "بأسلوبك الخاص.", "النمط", "قرينة،", "وليس حكماً قاطعاً."),
    "ja": ("あなたらしい", "文章を。", "パターンは", "手がかりであり、", "判定ではありません。"),
    "zh-cn": ("写出", "你自己的声音。", "一种写作模式只是", "线索，", "不是定论。"),
    "zh-tw": ("寫出", "你自己的聲音。", "一種寫作模式只是", "線索，", "不是定論。"),
    "ko": ("당신만의", "문체로 쓰세요.", "패턴은", "단서이지,", "판정이 아닙니다."),
    "hi": ("अपने अंदाज़ में", "लिखें।", "एक पैटर्न", "संकेत है,", "अंतिम निर्णय नहीं।"),
    "th": ("เขียนในแบบ", "ของคุณเอง", "รูปแบบการเขียนคือ", "เบาะแส", "ไม่ใช่คำตัดสิน"),
    "de": ("Schreiben Sie", "in Ihrem eigenen Stil.", "Ein Muster ist ein", "Hinweis,", "kein Urteil."),
    "es": ("Escribe con", "tu propia voz.", "Un patrón es una", "pista,", "no un veredicto."),
    "pt": ("Escreva com", "a sua própria voz.", "Um padrão é uma", "pista,", "não um veredito."),
    "my": ("သင့်ကိုယ်ပိုင်", "ဟန်ဖြင့် ရေးပါ။", "ရေးသားမှုပုံစံတစ်ခုသည်", "သဲလွန်စတစ်ခုသာဖြစ်ပြီး၊", "အဆုံးအဖြတ်မဟုတ်ပါ။"),
    "km": ("សរសេរតាម", "សំឡេងផ្ទាល់ខ្លួនរបស់អ្នក។", "លំនាំនៃការសរសេរ", "ជាតម្រុយមួយ", "មិនមែនជាការវិនិច្ឆ័យទេ។"),
    "lo": ("ຂຽນດ້ວຍ", "ສຽງຂອງເຈົ້າເອງ.", "ຮູບແບບແມ່ນ", "ເບາະແສ,", "ບໍ່ແມ່ນຄຳຕັດສິນ."),
    "fa": ("با صدای خودتان", "بنویسید.", "یک الگو فقط", "یک سرنخ است،", "نه حکم قطعی."),
    "ur": ("اپنے انداز میں", "لکھیں۔", "ایک طرزِ تحریر", "ایک اشارہ ہے،", "فیصلہ نہیں۔"),
    "he": ("כתבו", "בקול שלכם.", "דפוס הוא", "רמז,", "לא פסק דין."),
    "tet": ("Hakerek ho", "ita-nia lian rasik.", "Padraun ida mak", "indikasaun,", "la'ós vereditu."),
}
OLD_HELP = "Flags represent one region where a language is used. Website translations are machine-assisted and may need native-speaker review. Machine-assisted translations need native-speaker review. New Asian editions include localized quickstarts and shared English references."
NEW_HELP = "Flags represent one region where a language is used. Website and skill translations are machine-assisted and may need native-speaker review. New Asian editions include localized quickstarts and shared English references."
REVIEWED_FIXES = {'ne': {'Write like': 'आफ्नै शैलीमा', 'yourself.': 'लेख्नुहोस्।', 'A pattern is a': 'ढाँचा एउटा', 'clue,': 'संकेत हो,', 'not a verdict.': 'अन्तिम निर्णय होइन।'}, 'or': {'Write like': 'ନିଜ ଶୈଳୀରେ', 'yourself.': 'ଲେଖନ୍ତୁ।', 'A pattern is a': 'ଏକ ଲେଖନ ଶୈଳୀ', 'clue,': 'ଏକ ସଙ୍କେତ,', 'not a verdict.': 'ଚୂଡ଼ାନ୍ତ ନିଷ୍ପତ୍ତି ନୁହେଁ।'}, 'pa': {'Write like': 'ਆਪਣੀ ਆਵਾਜ਼ ਵਿੱਚ', 'yourself.': 'ਲਿਖੋ।', 'A pattern is a': 'ਇੱਕ ਰੁਝਾਨ ਇੱਕ', 'clue,': 'ਸੰਕੇਤ ਹੈ,', 'not a verdict.': 'ਅੰਤਿਮ ਫ਼ੈਸਲਾ ਨਹੀਂ।'}, 'tk': {'plays a vital role in ensuring reliability.': 'ygtybarlylygy üpjün etmekde möhüm rol oýnaýar.'}}
REVIEWED_FIXES.update({'cs': {"Editor's copy": 'Redakční kopie', 'Replay edit': 'Přehrát úpravu'}, 'de': {'Install': 'Installieren', "Editor's copy": 'Redaktionsfassung', 'Replay edit': 'Bearbeitung wiederholen'}, 'es': {'Replay edit': 'Repetir edición'}, 'it': {"Editor's copy": 'Copia di revisione', 'Replay edit': 'Ripeti modifica', 'Illustrative editing walkthrough': 'Esempio guidato di revisione', 'Fact checking': 'Verifica dei fatti', 'Quick setup': 'Configurazione rapida'}, 'pl': {'Light theme': 'Jasny motyw', 'Dark theme': 'Ciemny motyw', 'Replay edit': 'Odtwórz edycję', 'Copy rewrite prompt': 'Kopiuj polecenie przeredagowania', 'Personal skill directory': 'Osobisty katalog umiejętności'}, 'pt': {'Replay edit': 'Repetir edição', 'Fact checking': 'Verificação de factos'}, 'sk': {'Replay edit': 'Prehrať úpravu'}, 'tet': {'Main navigation': 'Navegasaun prinsipál', "Editor's copy": 'Kópia editór', 'Replay the illustrative edit': 'Haree fali ezemplu edisaun', 'Replay edit': 'Haree fali edisaun', 'Personal skill directory': 'Pasta pesoál ba abilidade', 'An editorial skill for AI agents. Find vague or repetitive writing, ask better questions, and revise what actually needs work. Keep the details that make the draft yours.': "Ferramenta edisaun ba ajente AI sira. Tenke buka hakerek ne'ebé vagu ka repete, husu perguntas di'ak liu, no reviza buat ne'ebé realmente presiza servisu. Mantein detál ne'ebé halo ró-fatin hanesan ne'e."}})
CONTEXT = {
    "Skip to content": "Go directly to the main content.",
    "Light": "Light theme",
    "Dark": "Dark theme",
    "System": "System theme",
    "Color theme": "Website appearance theme",
    "Draft": "Draft text",
    "Audit": "Writing review",
    "Revision": "Revised text",
    "Copy": "Copy to clipboard",
    "Copied": "Copied to clipboard",
    "Retry": "Try again",
    "Read-only": "Read only; no editing.",
    "License": "Software license",
    "Issues": "Report issues",
    "Open-source. Yours to use.": "Open source. Free for you to use.",
    "MIT licensed": "MIT license",
    "Revise the flagged passages separately.": "Edit each marked passage individually.",
}
def split_phrase(text):
    text = text.strip()
    words = text.split()
    if len(words) >= 2:
        # Keep a meaningful ending instead of translating isolated fragments.
        n = max(1, len(words) - max(1, len(words)//3))
        return " ".join(words[:n]), " ".join(words[n:])
    # Scripts without word spaces: avoid splitting combining characters.
    chars=list(text)
    pos=max(1,len(chars)//2)
    while pos < len(chars)-1 and unicodedata.combining(chars[pos]):
        pos += 1
    if len(chars)<2:
        raise ValueError(f"Unusable heading: {text!r}")
    return "".join(chars[:pos]), "".join(chars[pos:])

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model",type=Path)
    parser.add_argument("--device",choices=["cpu","cuda"],default="cpu")
    args=parser.parse_args()
    sp=spm.SentencePieceProcessor(model_file=str(args.model/"spiece.model"))
    translator=ctranslate2.Translator(str(args.model),device=args.device,compute_type="int8_float16" if args.device=="cuda" else "int8",intra_threads=4)
    for code in LANGUAGES:
        file=ROOT/"website/i18n"/f"{code}.json"
        data=json.loads(file.read_text(encoding="utf-8"))
        if code == "en":
            file.write_text(json.dumps(source_catalog(),ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
            continue
        if code in {"fr","vi"}:
            if OLD_HELP in data:
                data[NEW_HELP]=data.pop(OLD_HELP)
                file.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
            continue
        tcode=f"<2{TAGS.get(code,code)}>"
        requests={key:CONTEXT.get(key,key) for key,value in data.items() if (key==value or not any(c.isalpha() for c in value)) and key not in {"Original Writer","GitHub"}}
        requests.update({key: CONTEXT[key] for key in ("Draft","Audit","Revision","Color theme")})
        if OLD_HELP in data:
            requests.update({"__help_1":"Flags represent one region where a language is used.",
                             "__help_2":"Website and skill translations are machine-assisted and may need native-speaker review.",
                             "__help_3":"New Asian editions include localized quickstarts and shared English references."})
        if code not in HEADLINES:
            requests.update({"__hero":"Write in your own voice.","__clue":"A pattern is a clue.","__verdict":"It is not a verdict."})
        encoded=[sp.encode(tcode+" "+phrase,out_type=str)+["</s>"] for phrase in requests.values()]
        result=translator.translate_batch(encoded,beam_size=1,max_batch_size=16,max_decoding_length=128)
        translated={k:sp.decode(r.hypotheses[0]).strip() for k,r in zip(requests,result,strict=True)}
        if OLD_HELP in data:
            data[NEW_HELP]=" ".join(translated.pop(k) for k in ("__help_1","__help_2","__help_3"))
            del data[OLD_HELP]
            translated.pop(OLD_HELP,None)
        if code in HEADLINES:
            first,second,clue,em,verdict=HEADLINES[code]
        else:
            first,second=split_phrase(translated.pop("__hero"))
            clue,em=split_phrase(translated.pop("__clue"))
            verdict=translated.pop("__verdict")
        for key,value in translated.items():
            if value and any(c.isalpha() for c in value) and all(t in value for t in ("Original Writer","authentic-ai","Linux","GitHub","ZIP","MIT","68") if t in key):
                data[key]=value
        data.update({"Write like":first,"yourself.":second,"A pattern is a":clue,"clue,":em,"not a verdict.":verdict})
        if code=="ar":
            data.update({"Draft":"المسودة","Audit":"المراجعة","Revision":"النص المنقّح","How it works":"كيف يعمل","Light":"فاتح","Dark":"داكن","System":"النظام","Copy":"نسخ","Copied":"تم النسخ","Get the skill":"حمّل المهارة","Language edition":"إصدار اللغة","Skip to content":"انتقل إلى المحتوى"})
        data.update(REVIEWED_FIXES.get(code,{}))
        file.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print(code,flush=True)
if __name__=="__main__":
    main()
