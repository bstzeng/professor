# -*- coding: utf-8 -*-
"""〈狗與貓的品種〉的品種參數與資料（體型、體重為一般範圍的約略值）。"""
from kdg_draw import Dog, Cat

DOGS, CATS = {}, {}


def dog(key, name, **k):
    info = dict((x, k.pop(x)) for x in ("cm_t", "kg", "origin", "life", "f", "note", "group") if x in k)
    d = Dog(**k)
    d.key, d.name = key, name
    d.__dict__.update(info)
    DOGS[key] = d


def cat(key, name, **k):
    info = dict((x, k.pop(x)) for x in ("kg", "origin", "life", "f", "note") if x in k)
    c = Cat(**k)
    c.key, c.name = key, name
    c.__dict__.update(info)
    CATS[key] = c


# ---- 小型犬 ----
dog("poodle", u"貴賓犬（玩具貴賓）", cm=26, bl=1.0, leg=0.58, snout=0.95, ear="long", tail="up", coat="curly", c1="#b9733c",
    cm_t=u"約 24～28 公分", kg=u"約 2～4", origin=u"法國／德國", life=u"約 12～15 年", group="small",
    f=[u"捲曲、幾乎不掉毛的毛", u"長長下垂的耳朵", u"腿長、身體方正"], note=u"台灣最常見的小型犬之一，非常聰明；不易掉毛但需要定期美容。")
dog("pom", u"博美犬", cm=22, bl=0.95, leg=0.42, snout=0.35, head=1.1, ear="prick", earlen=0.5, tail="plume_over", coat="double", c1="#e08a2e",
    cm_t=u"約 18～24 公分", kg=u"約 1.5～3", origin=u"德國（波美拉尼亞）", life=u"約 12～16 年", group="small",
    f=[u"蓬鬆的雙層毛，看起來像一顆毛球", u"小小的立耳", u"捲在背上的蓬鬆尾巴", u"短短的狐狸臉"], note=u"是德國狐狸犬的小型版本；活潑愛叫，要注意膝蓋骨與氣管問題。")
dog("chi", u"吉娃娃", cm=18, bl=1.05, leg=0.55, snout=0.3, head=1.3, ear="bat", earlen=1.3, tail="sickle", coat="smooth", c1="#d9a466", pat="white_chest", c2="#f3e7d3",
    cm_t=u"約 15～23 公分", kg=u"約 1.5～3", origin=u"墨西哥", life=u"約 14～17 年", group="small",
    f=[u"圓圓的「蘋果頭」", u"又大又挺的耳朵", u"大眼睛、短吻"], note=u"世界上最小的犬種之一；怕冷，個性勇敢甚至有點兇。")
dog("yorkie", u"約克夏", cm=21, bl=1.05, leg=0.42, snout=0.6, ear="prick", earlen=0.6, tail="up", coat="long", c1="#5d6b78", c2="#c9924f", pat="tan",
    cm_t=u"約 18～23 公分", kg=u"約 2～3", origin=u"英國", life=u"約 13～16 年", group="small",
    f=[u"長而直、像絲一樣的毛", u"藍灰色的身體配上金褐色的頭和腳", u"小立耳"], note=u"原本是英國礦坑抓老鼠的狗；毛像人的頭髮，需要常梳理。")
dog("maltese", u"馬爾濟斯", cm=22, bl=1.1, leg=0.4, snout=0.5, ear="long", tail="plume_over", coat="long", c1="#f7f4ee",
    cm_t=u"約 20～25 公分", kg=u"約 2～4", origin=u"地中海馬爾他", life=u"約 12～15 年", group="small",
    f=[u"全身純白的長毛", u"長毛蓋住的垂耳", u"黑眼睛、黑鼻子"], note=u"古老的伴侶犬；白毛容易有淚痕。")
dog("shihtzu", u"西施犬", cm=25, bl=1.25, leg=0.36, snout=0.2, head=1.15, ear="long", tail="plume_over", coat="long", c1="#d6b88f", c2="#f5efe6", pat="white_chest",
    cm_t=u"約 20～28 公分", kg=u"約 4～7", origin=u"中國西藏／中國宮廷", life=u"約 10～16 年", group="small",
    f=[u"扁短的臉", u"長毛垂地，常綁小辮子", u"捲在背上的尾巴"], note=u"短吻犬，天熱容易呼吸困難；眼睛突出要小心受傷。")
dog("peke", u"北京犬", cm=20, bl=1.35, leg=0.3, snout=0.12, head=1.2, ear="long", tail="plume_over", coat="long", c1="#c98c4a",
    cm_t=u"約 15～23 公分", kg=u"約 3～6", origin=u"中國", life=u"約 12～14 年", group="small",
    f=[u"極扁的臉", u"腿很短、身體像獅子", u"頸部厚厚的鬃毛"], note=u"中國宮廷的犬種，外型像小獅子；同樣有短吻犬的呼吸問題。")
dog("frenchie", u"法國鬥牛犬", cm=31, bl=1.0, leg=0.45, snout=0.12, head=1.25, ear="bat", earlen=1.2, tail="stub", coat="smooth", c1="#d8b98c",
    cm_t=u"約 28～33 公分", kg=u"約 8～13", origin=u"法國", life=u"約 10～12 年", group="small",
    f=[u"像蝙蝠一樣的大立耳", u"扁臉與皺摺", u"結實的肌肉身體、短尾巴"], note=u"近年很受歡迎的短吻犬；怕熱、容易有呼吸與脊椎問題。")
dog("pug", u"巴哥犬", cm=30, bl=1.05, leg=0.45, snout=0.1, head=1.25, ear="rose", tail="curl", coat="smooth", c1="#d8bf98", c3="#2a221d",
    cm_t=u"約 25～33 公分", kg=u"約 6～8", origin=u"中國", life=u"約 12～15 年", group="small",
    f=[u"扁臉加上黑色的面罩", u"額頭的深皺紋", u"捲成圓圈的尾巴"], note=u"源自中國的古老犬種；短吻，天熱要特別注意。")
dog("dachs", u"臘腸犬", cm=22, bl=2.0, leg=0.28, snout=1.1, ear="long", tail="sickle", coat="smooth", c1="#8b4a22",
    cm_t=u"約 13～23 公分（迷你）", kg=u"約 4～5（迷你）", origin=u"德國", life=u"約 12～16 年", group="small",
    f=[u"身體很長、腿很短", u"長長的垂耳", u"細長的吻部"], note=u"原本是鑽進洞裡獵獾的獵犬；長背容易椎間盤突出，要避免爬樓梯和跳沙發。")
dog("corgi", u"柯基犬", cm=28, bl=1.7, leg=0.3, snout=0.8, ear="prick", earlen=1.25, tail="stub", coat="double", c1="#d98b3f", c2="#fbf4ea", pat="white_chest",
    cm_t=u"約 25～30 公分", kg=u"約 10～14", origin=u"英國威爾斯", life=u"約 12～15 年", group="small",
    f=[u"大大的立耳", u"短腿長身", u"很短的尾巴（潘布魯克）、像吐司的屁股"], note=u"原本是牧牛犬，會咬牛腳跟趕牛；英國女王伊莉莎白二世的愛犬。")
# ---- 中型犬 ----
dog("shiba", u"柴犬", cm=38, bl=1.15, leg=0.5, snout=0.75, ear="prick", earlen=0.8, tail="curl", coat="double", c1="#d4823c", c2="#f6e8d2", pat="urajiro",
    cm_t=u"約 35～41 公分", kg=u"約 8～11", origin=u"日本", life=u"約 13～16 年", group="medium",
    f=[u"三角形的立耳", u"捲在背上的尾巴", u"臉頰、喉嚨與腹部的白色「裏白」"], note=u"日本最古老的犬種之一；獨立、愛乾淨，有時很固執。")
dog("akita", u"秋田犬", cm=66, bl=1.1, leg=0.52, snout=0.65, head=1.15, ear="prick", earlen=0.55, tail="curl", coat="double", c1="#cc7a35", c2="#f6e8d2", pat="urajiro",
    cm_t=u"約 58～70 公分", kg=u"約 30～50", origin=u"日本", life=u"約 10～13 年", group="large",
    f=[u"大型的柴犬模樣，但頭更寬", u"較小、略向前傾的立耳", u"粗大的捲尾"], note=u"「忠犬八公」就是秋田犬；忠誠但對陌生狗可能有攻擊性。")
dog("beagle", u"米格魯", cm=36, bl=1.15, leg=0.5, snout=0.9, ear="long", tail="up", coat="smooth", c1="#c98a4b", c2="#f7f1e8", c3="#2a221d", pat="tricolor",
    cm_t=u"約 33～40 公分", kg=u"約 9～11", origin=u"英國", life=u"約 12～15 年", group="medium",
    f=[u"黑、褐、白三色", u"長長的垂耳", u"尾巴高舉、尾尖白色"], note=u"嗅覺非常好的獵兔犬，常擔任機場的檢疫犬；精力旺盛、愛叫。")
dog("bc", u"邊境牧羊犬", cm=52, bl=1.15, leg=0.52, snout=0.85, ear="semi", tail="plume", coat="long", c1="#222", c2="#f7f4ee", pat="white_chest",
    cm_t=u"約 46～56 公分", kg=u"約 14～20", origin=u"英國與蘇格蘭邊境", life=u"約 12～15 年", group="medium",
    f=[u"黑白相間（最常見）", u"半立耳", u"專注的眼神與壓低身體的牧羊姿勢"], note=u"公認最聰明的犬種之一；需要大量運動與動腦，否則容易拆家。")
dog("bulldog", u"英國鬥牛犬", cm=38, bl=1.25, leg=0.38, snout=0.1, head=1.35, ear="rose", tail="stub", coat="smooth", c1="#f2ece2", c3="#b7783e", pat="patches",
    cm_t=u"約 31～40 公分", kg=u"約 18～25", origin=u"英國", life=u"約 8～10 年", group="medium",
    f=[u"寬大的頭與下垂的臉頰", u"短腿、寬胸", u"玫瑰耳"], note=u"外型溫和但健康問題多：呼吸困難、皮膚皺褶發炎，大多需要剖腹生產。")
dog("schnauzer", u"迷你雪納瑞", cm=33, bl=1.0, leg=0.55, snout=0.95, ear="semi", tail="up", coat="wire", c1="#7a7d80", c2="#d9d9d4", beard=True,
    cm_t=u"約 30～36 公分", kg=u"約 5～8", origin=u"德國", life=u"約 12～15 年", group="small",
    f=[u"濃密的鬍子和眉毛", u"椒鹽色的剛毛", u"方正的身體"], note=u"「Schnauzer」在德文是「鼻子」的意思，就是指那撮鬍子。")
dog("bichon", u"比熊犬", cm=27, bl=1.1, leg=0.5, snout=0.55, head=1.15, ear="long", tail="plume_over", coat="curly", c1="#fbf8f2",
    cm_t=u"約 23～30 公分", kg=u"約 3～6", origin=u"地中海地區（法國）", life=u"約 12～15 年", group="small",
    f=[u"純白蓬鬆的捲毛", u"修剪成圓球狀的頭", u"捲在背上的尾巴"], note=u"不易掉毛、個性開朗；常被修剪成「棉花糖」造型。")
# ---- 大型犬 ----
dog("golden", u"黃金獵犬", cm=58, bl=1.15, leg=0.5, snout=0.95, ear="drop", tail="plume", coat="long", c1="#d9a24e",
    cm_t=u"約 51～61 公分", kg=u"約 25～34", origin=u"英國蘇格蘭", life=u"約 10～12 年", group="large",
    f=[u"金黃色、波浪狀的長毛", u"尾巴和腿後方的飾毛", u"溫和的表情"], note=u"溫和友善，常擔任導盲犬與治療犬；癌症與髖關節問題較常見。")
dog("lab", u"拉布拉多", cm=57, bl=1.1, leg=0.5, snout=0.9, ear="drop", tail="otter", coat="smooth", c1="#e6c27f",
    cm_t=u"約 55～62 公分", kg=u"約 25～36", origin=u"加拿大紐芬蘭", life=u"約 10～12 年", group="large",
    f=[u"短而濃密的毛（黃、黑、巧克力色）", u"粗壯的「水獺尾」", u"寬頭與溫和的眼神"], note=u"台灣導盲犬最常見的犬種；愛吃、容易胖。")
dog("husky", u"西伯利亞哈士奇", cm=55, bl=1.15, leg=0.52, snout=0.85, ear="prick", earlen=0.75, tail="sickle", coat="double", c1="#6b7178", c3="#3f444a", c2="#f4f4f4", pat="mask",
    cm_t=u"約 51～60 公分", kg=u"約 16～27", origin=u"俄羅斯西伯利亞", life=u"約 12～14 年", group="large",
    f=[u"臉上的面具花紋", u"常見藍色眼睛或異色瞳", u"直立的耳朵、像狼的外型"], note=u"雪橇犬，非常怕熱；在台灣夏天要特別注意中暑。")
dog("malamute", u"阿拉斯加雪橇犬", cm=63, bl=1.15, leg=0.5, snout=0.75, head=1.15, ear="prick", earlen=0.55, tail="plume_over", coat="double", c1="#7a7f86", c3="#4a4f56", c2="#f4f4f4", pat="mask",
    cm_t=u"約 58～66 公分", kg=u"約 34～45", origin=u"美國阿拉斯加", life=u"約 10～14 年", group="large",
    f=[u"比哈士奇更大更壯", u"眼睛多為褐色", u"捲在背上的蓬鬆尾巴"], note=u"拉重物的雪橇犬；和哈士奇最好的分辨方法是體型、眼睛顏色與尾巴。")
dog("gsd", u"德國牧羊犬", cm=62, bl=1.2, leg=0.5, snout=1.0, ear="prick", earlen=1.15, tail="plume", coat="double", c1="#b7773a", c3="#1f1a16", pat="saddle",
    cm_t=u"約 55～65 公分", kg=u"約 22～40", origin=u"德國", life=u"約 9～13 年", group="large",
    f=[u"背上黑色的「鞍」", u"大而直的立耳", u"後腿傾斜的站姿"], note=u"常見的警犬、搜救犬；聰明服從，需要訓練與運動。")
dog("dobe", u"杜賓犬", cm=68, bl=1.0, leg=0.58, snout=1.05, ear="drop", tail="stub", coat="smooth", c1="#1f1a16", c2="#a5592a", pat="tan",
    cm_t=u"約 63～72 公分", kg=u"約 32～45", origin=u"德國", life=u"約 10～13 年", group="large",
    f=[u"黑色身體配上褐色斑紋（眉毛、口吻、腳）", u"修長、肌肉線條明顯", u"短尾"], note=u"許多國家已禁止為了外型剪耳斷尾；自然的杜賓犬其實是垂耳長尾。")
dog("rottie", u"羅威那", cm=63, bl=1.1, leg=0.5, snout=0.7, head=1.2, ear="drop", earlen=0.7, tail="stub", coat="smooth", c1="#1f1a16", c2="#a5592a", pat="tan",
    cm_t=u"約 56～69 公分", kg=u"約 35～60", origin=u"德國", life=u"約 9～10 年", group="large",
    f=[u"和杜賓相同的黑褐色花紋", u"更寬的頭與更壯的身體", u"小三角垂耳"], note=u"強壯的護衛犬；需要從小社會化與訓練。")
dog("samoyed", u"薩摩耶", cm=55, bl=1.1, leg=0.5, snout=0.75, ear="prick", earlen=0.6, tail="plume_over", coat="double", c1="#fbfbf8",
    cm_t=u"約 48～60 公分", kg=u"約 17～30", origin=u"俄羅斯西伯利亞", life=u"約 12～14 年", group="large",
    f=[u"全身蓬鬆的白毛", u"嘴角上揚的「微笑」", u"捲在背上的尾巴"], note=u"被稱為「微笑天使」；掉毛量驚人、怕熱。")
dog("pyr", u"大白熊犬", cm=72, bl=1.15, leg=0.5, snout=0.75, head=1.15, ear="drop", earlen=0.6, tail="plume", coat="long", c1="#f7f4ee",
    cm_t=u"約 65～81 公分", kg=u"約 40～55", origin=u"法國與西班牙的庇里牛斯山", life=u"約 10～12 年", group="large",
    f=[u"巨大的白色身體", u"小垂耳", u"後腳有兩個狼爪"], note=u"守護羊群的大型犬；很溫和但需要大空間。")
dog("berner", u"伯恩山犬", cm=66, bl=1.1, leg=0.5, snout=0.75, head=1.1, ear="drop", earlen=0.7, tail="plume", coat="long", c1="#1f1a16", c2="#f7f4ee", c3="#a5592a", pat="white_chest",
    cm_t=u"約 58～70 公分", kg=u"約 35～55", origin=u"瑞士", life=u"約 7～10 年", group="large",
    f=[u"黑、白、紅褐三色", u"胸前白色的十字", u"長而柔軟的毛"], note=u"溫和的大型犬；壽命較短，癌症比例高。")
dog("dane", u"大丹狗", cm=80, bl=1.0, leg=0.58, snout=1.0, head=1.1, ear="drop", earlen=0.7, tail="down", coat="smooth", c1="#d6aa6c",
    cm_t=u"約 71～86 公分", kg=u"約 45～80", origin=u"德國", life=u"約 7～10 年", group="large",
    f=[u"非常高大", u"方正的頭", u"細長的尾巴"], note=u"世界上最高的犬種之一，被稱為「溫柔的巨人」。")
# ---- 台灣犬與米克斯 ----
dog("formosan", u"台灣犬", cm=48, bl=1.1, leg=0.55, snout=0.85, ear="prick", earlen=0.9, tail="sickle", coat="smooth", c1="#2a2420",
    cm_t=u"約 43～52 公分", kg=u"約 12～18", origin=u"台灣", life=u"約 12～15 年", group="medium",
    f=[u"像蝙蝠翅膀一樣的大立耳", u"杏仁眼、精瘦的體型", u"鐮刀尾；常見黑色、虎斑、黃色"], note=u"源自台灣原住民的獵犬；聰明、警覺性高、對主人非常忠誠。")
dog("mutt", u"米克斯（黃狗）", cm=50, bl=1.12, leg=0.53, snout=0.85, ear="semi", tail="sickle", coat="smooth", c1="#c99358", c2="#f3e3c8", pat="white_chest",
    cm_t=u"依個體而異", kg=u"依個體而異", origin=u"台灣各地", life=u"約 12～16 年", group="medium",
    f=[u"外型多樣", u"台灣常見黃色、黑色與白色", u"通常比純種犬健壯"], note=u"「米克斯」是英文 mix（混種）的音譯；收容所裡有很多等待認養的米克斯。")

# ---- 貓 ----
cat("mix_tabby", u"米克斯：虎斑貓", face="round", pat="tabby", c1="#b88a5a", c3="#5a3e26", eye="#c9a227",
    kg=u"約 3～6", origin=u"世界各地", life=u"約 12～18 年", f=[u"額頭的「M」字紋", u"身上的條紋", u"眼角延伸的線條"], note=u"虎斑是最古老、最常見的花色，接近野貓的保護色。")
cat("mix_calico", u"米克斯：三花貓", face="round", pat="calico", c1="#f4efe6", c2="#f4efe6", c3="#2b2522", eye="#d9a92b",
    kg=u"約 3～5", origin=u"世界各地", life=u"約 12～18 年", f=[u"白、橘、黑三色", u"色塊分明"], note=u"三花貓幾乎都是母貓，因為決定橘色與黑色的基因在 X 染色體上。")
cat("mix_tux", u"米克斯：賓士貓", face="round", pat="tuxedo", c1="#1f1f22", c2="#f6f4ef", eye="#c9b22a",
    kg=u"約 3～6", origin=u"世界各地", life=u"約 12～18 年", f=[u"黑色身體加白色胸口與腳掌", u"像穿著燕尾服"], note=u"台灣暱稱「賓士貓」，因為臉上的白色像賓士的標誌。")
cat("mix_orange", u"米克斯：橘貓", face="round", pat="tabby", c1="#e39a4a", c3="#b8642a", eye="#c9a227",
    kg=u"約 4～7", origin=u"世界各地", life=u"約 12～18 年", f=[u"橘色身體與深橘條紋", u"多為公貓"], note=u"橘貓大約八成是公貓；網路上常說「十隻橘貓九隻胖」。")
cat("mix_tortie", u"米克斯：玳瑁貓", face="round", pat="tortie", c1="#3a2c26", c3="#1d1714", eye="#d9a92b",
    kg=u"約 3～5", origin=u"世界各地", life=u"約 12～18 年", f=[u"黑色與橘色混雜", u"沒有大塊白色"], note=u"和三花一樣，幾乎都是母貓。")
cat("bsh", u"英國短毛貓", face="round", ear="small", c1="#8e98a3", eye="#e08a2a",
    kg=u"約 4～8", origin=u"英國", life=u"約 12～17 年", f=[u"圓臉、圓眼、胖嘟嘟的臉頰", u"藍灰色（最經典）", u"橘銅色的眼睛"], note=u"個性穩定溫和，常被說像《愛麗絲夢遊仙境》的柴郡貓。")
cat("ash", u"美國短毛貓", face="round", pat="tabby", c1="#c8ccd0", c3="#3a3d40", eye="#58a04b",
    kg=u"約 4～7", origin=u"美國", life=u"約 15～20 年", f=[u"銀底黑色的「標靶」條紋（經典虎斑）", u"結實的體型"], note=u"祖先是跟著移民船抓老鼠的貓；健康、好照顧。")
cat("persian", u"波斯貓", face="flat", ear="small", coat="long", ruff=True, c1="#f5f3ef", eye="#e08a2a", nose_flat=True,
    kg=u"約 3～6", origin=u"伊朗（波斯）", life=u"約 12～15 年", f=[u"非常扁的臉", u"長而蓬鬆的毛", u"頸部的厚飾毛"], note=u"需要每天梳毛；扁臉容易有淚痕、呼吸與牙齒問題。")
cat("exotic", u"異國短毛貓", face="flat", ear="small", c1="#c9925a", pat="tabby", c3="#8a5a2b", eye="#e08a2a", nose_flat=True,
    kg=u"約 3～6", origin=u"美國", life=u"約 12～15 年", f=[u"和波斯貓一樣的扁臉", u"短而濃密的毛"], note=u"被暱稱為「懶人版波斯貓」——同樣的臉，但毛短好整理（俗稱加菲貓）。")
cat("ragdoll", u"布偶貓", face="square", coat="semi", pat="point", c1="#f2ece2", c3="#8a7a6a", eye="#3b7dd8", ruff=True,
    kg=u"約 5～9", origin=u"美國", life=u"約 12～17 年", f=[u"藍色眼睛", u"重點色：臉、耳、尾巴顏色較深", u"半長毛與白色手套"], note=u"抱起來會全身放鬆，像布偶一樣；體型大、個性溫和。")
cat("maine", u"緬因貓", face="square", ear="large", coat="long", pat="tabby", c1="#8a6a4a", c3="#3b2b1e", eye="#c9a227", ruff=True, tufts=True,
    kg=u"約 5～11", origin=u"美國緬因州", life=u"約 12～15 年", f=[u"非常大的體型", u"耳朵尖端有像山貓的簇毛", u"蓬鬆的大尾巴"], note=u"最大的家貓品種之一；被稱為「溫柔的巨人」。")
cat("fold", u"蘇格蘭摺耳貓", face="round", ear="fold", c1="#9aa3ad", eye="#e0a02a",
    kg=u"約 3～6", origin=u"英國蘇格蘭", life=u"約 11～14 年", f=[u"向前下摺的耳朵", u"圓臉、圓眼"], note=u"摺耳來自影響軟骨的基因突變，會造成全身的骨骼與關節疾病（骨軟骨發育不良），許多國家已不鼓勵繁殖。")
cat("siamese", u"暹羅貓", face="wedge", ear="large", pat="point", c1="#efe6d6", c3="#4a3a30", eye="#3b7dd8",
    kg=u"約 3～5", origin=u"泰國", life=u"約 15～20 年", f=[u"倒三角形的臉與大耳朵", u"藍色杏仁眼", u"臉、耳、腳、尾巴的深色重點色"], note=u"非常愛說話、黏人；重點色會隨體溫變化，身體較冷的部位顏色較深。")
cat("oriental", u"東方短毛貓", face="wedge", ear="large", c1="#2b2b2e", eye="#58a04b",
    kg=u"約 3～5", origin=u"英國／泰國", life=u"約 12～15 年", f=[u"和暹羅貓一樣的臉型與大耳朵", u"全身單色或其他花色", u"綠色杏仁眼"], note=u"可以說是「沒有重點色的暹羅貓」。")
cat("rblue", u"俄羅斯藍貓", face="modified", ear="large", c1="#7f8c99", eye="#58a04b",
    kg=u"約 3～6", origin=u"俄羅斯", life=u"約 15～20 年", f=[u"銀藍色的短毛", u"翠綠色的眼睛", u"嘴角微微上揚"], note=u"毛色帶有銀色光澤；個性害羞安靜。")
cat("bengal", u"孟加拉貓", face="modified", c1="#d9a95c", c3="#3a2a1a", eye="#58a04b", spots=True,
    kg=u"約 4～7", origin=u"美國（家貓與亞洲豹貓雜交）", life=u"約 12～16 年", f=[u"像豹一樣的玫瑰斑點", u"毛有光澤", u"肌肉結實"], note=u"精力旺盛、喜歡玩水，需要大量的遊戲與活動空間。")
cat("sphynx", u"斯芬克斯（無毛貓）", face="modified", ear="large", coat="hairless", c1="#e8c3b5", eye="#58a04b",
    kg=u"約 3～5", origin=u"加拿大", life=u"約 12～15 年", f=[u"幾乎沒有毛", u"大耳朵與皺褶的皮膚"], note=u"不是真的完全無毛，而是有一層細絨毛；怕冷、需要定期洗澡。")
cat("munchkin", u"曼赤肯（短腿貓）", face="round", leg="short", pat="tabby", c1="#c9b18f", c3="#6a5236", eye="#c9a227",
    kg=u"約 2～4", origin=u"美國", life=u"約 12～15 年", f=[u"非常短的腿", u"正常大小的身體"], note=u"短腿來自基因突變，對脊椎和關節的長期影響仍有爭議。")
