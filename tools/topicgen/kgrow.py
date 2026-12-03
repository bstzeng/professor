# -*- coding: utf-8 -*-
"""自我成長系列（時間管理、習慣、學習、情緒、決策、談判、人際、正念、斷捨離）的共用工具。
沿用 kbio 的小測驗（initQuiz）與時間軸（initTimeline）。"""
from kx_base import lib, kit
import kbio

NOTE = u"本課整理自心理學、行為科學與管理學的公開研究與書籍；研究數字為約略值，個人效果因人而異。互動元件是示意模型，不能取代專業的醫療、心理或法律建議。"


def make(prefix, icon, js, names, note=None):
    full = dict(names)
    full["timeline"] = "initTimeline"
    full["quiz"] = "initQuiz"
    LIB = lib(prefix + "-w", "__%sLib" % prefix, kbio.TL_JS + js, full)
    lesson, W = kit(icon, prefix + "-w", LIB, note or NOTE)

    def L(title, desc, body, point, check, goals=None):
        t = title.split(u"：")[0]
        g = goals or [u"理解「%s」在說什麼" % t, u"認識背後的研究與例子", u"在自己的生活中試著用用看"]
        return lesson(title, desc, g, body, point, check)
    return LIB, L, W


def quiz(W, q, qs):
    return W({"t": "quiz", "q": q, "qs": qs})
