# -*- coding: utf-8 -*-
from kx_base import table, guide
import kdg_b
import kdg_a as K

drows = [[g.name, g.origin, g.cm_t, g.kg, g.life, u"第 %d 課" % K.LESSON_OF.get(k, 0)] for k, g in K.DOGS.items()]
crows = [[c.name, c.origin, c.kg, c.life, u"第 %d 課" % K.LESSON_OF.get(k, 0)] for k, c in K.CATS.items()]
REFERENCES = [table(u"速查表", u"狗與貓品種速查表", u"原產地、體型與壽命", [
  (u"犬種", [u"品種", u"原產地", u"肩高", u"體重（公斤）", u"壽命", u"課次"], drows),
  (u"貓", [u"品種", u"原產地", u"體重（公斤）", u"壽命", u"課次"], crows),
  (u"耳型", [u"耳型", u"例子"], [[u"立耳", u"柴犬、哈士奇、台灣犬"], [u"蝙蝠耳", u"法鬥、吉娃娃、柯基"], [u"半立耳", u"邊境牧羊犬、雪納瑞"], [u"垂耳", u"黃金獵犬、拉布拉多"], [u"長垂耳", u"米格魯、臘腸、貴賓"], [u"玫瑰耳", u"巴哥、英國鬥牛犬"]]),
]), guide(u"互動實驗室", u"狗與貓互動實驗室", [(u"剪影測驗（第 1 課）", K.QUIZ_ALL), (u"特徵篩選器（第 6 課）", K.FILTER), (u"體型比較（第 2 課）", K.SIZE), (u"生活適合度（第 37 課）", K.MATCH)], K.KDGLIB, u"本課程的四個互動練習")]
