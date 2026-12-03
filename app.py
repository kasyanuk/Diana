# -*- coding: utf-8 -*-
"""НА СВЯЗИ — Honda × Связь. Однофайловое приложение на стандартной библиотеке Python. Версия 9.0 — финальная проверка наложений текста, эмодзи и элементов интерфейса на всех слайдах.
Запуск: python app.py
"""
from __future__ import annotations
import os, json, html, mimetypes
from pathlib import Path
from urllib.parse import urlparse, unquote
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
ROOT=Path(__file__).resolve().parent
MEDIA=ROOT/"media"
PHOTOS = [
 {'file':'diana_01.jpg','caption':'Тихий момент, который хочется сохранить','alt':'Фотография Дианы'},
 {'file':'diana_02.jpg','caption':'Маленькое воспоминание','alt':'Фотография Дианы'},
 {'file':'diana_03.jpg','caption':'Просто Диана','alt':'Фотография Дианы'},
 {'file':'diana_04.jpg','caption':'Кадр в копилку хороших моментов','alt':'Фотография Дианы'},
 {'file':'diana_05.jpg','caption':'Та самая атмосфера','alt':'Фотография Дианы'},
 {'file':'diana_06.jpg','caption':'Ещё одно воспоминание','alt':'Фотография Дианы'},
 {'file':'diana_07.jpg','caption':'Маленькая часть большой истории','alt':'Фотография Дианы'},
 {'file':'diana_08.jpg','caption':'И пусть таких воспоминаний будет больше','alt':'Фотография Дианы'},
 {'file':'diana_09.jpg','caption':'Та самая улыбка в начале осени','alt':'Фотография Дианы'},
 {'file':'diana_10.jpg','caption':'Маленькая шалость между делами','alt':'Фотография Дианы'},
 {'file':'diana_11.jpg','caption':'Один из любимых кадров','alt':'Фотография Дианы'},
 {'file':'diana_12.jpg','caption':'Тихий момент за ноутбуком','alt':'Фотография Дианы'},
 {'file':'diana_13.jpg','caption':'Когда день оказался длинным','alt':'Фотография Дианы'},
 {'file':'diana_14.jpg','caption':'Кадр, который хочется пересматривать 🎀','alt':'Фотография Дианы'},
 {'file':'diana_15.jpg','caption':'Улыбка среди обычного учебного дня','alt':'Фотография Дианы'},
 {'file':'diana_16.jpg','caption':'Маленький уютный момент 🧸','alt':'Фотография Дианы'},
 {'file':'diana_17.jpg','caption':'Тихая улыбка среди учебного дня','alt':'Фотография Дианы'},
 {'file':'diana_18.jpg','caption':'Взгляд, который хочется сохранить','alt':'Фотография Дианы'},
 {'file':'diana_19.jpg','caption':'Маленькая смешная пауза','alt':'Фотография Дианы'},
 {'file':'diana_20.jpg','caption':'Момент с любимым перекусом','alt':'Фотография Дианы'},
 {'file':'diana_21.jpg','caption':'Когда день стал слишком длинным','alt':'Фотография Дианы'},
]
VIDEOS = [{'file': 'video_01.mp4', 'poster': 'video_01.jpg', 'title': 'Немного осторожности', 'description': 'Один из роликов из вашей подборки.'}, {'file': 'video_02.mp4', 'poster': 'video_02.jpg', 'title': 'Спасибо за нашу дружбу', 'description': 'Видео с благодарностью за человека, который появился рядом.'}, {'file': 'video_03.mp4', 'poster': 'video_03.jpg', 'title': 'Хочу говорить с тобой каждый день', 'description': 'Про сообщения, даже если ответ приходит не сразу.'}, {'file': 'video_04.mp4', 'poster': 'video_04.jpg', 'title': 'Даже когда холодно', 'description': 'Про желание оставаться на связи и отвечать друг другу.'}, {'file': 'video_05.mp4', 'poster': 'video_05.jpg', 'title': 'Для улыбки', 'description': 'Немного юмора в вашей коллекции видео.'}, {'file': 'video_06.mp4', 'poster': 'video_06.jpg', 'title': 'Можно рассказать обо всём', 'description': 'Про доверие и возможность поделиться тем, что тревожит.'}, {'file': 'video_07.mp4', 'poster': 'video_07.jpg', 'title': 'Важно не терять друг друга', 'description': 'Про честность, понимание и желание всё исправить.'}, {'file': 'video_08.mp4', 'poster': 'video_08.jpg', 'title': 'Зимний момент', 'description': 'Ещё один ролик из присланного архива.'}, {'file': 'video_09.mp4', 'poster': 'video_09.jpg', 'title': 'Кого мы встретили в 2026 году', 'description': 'Ролик с вопросом о самом важном знакомстве года.'}, {'file': 'video_10.mp4', 'poster': 'video_10.jpg', 'title': 'Самый милый ролик', 'description': 'Видео, которое ты выделил в отдельную подборку.'}]
TIMELINE = [
 {'date': '01.09.2026', 'title': 'День знакомства', 'text': 'День, с которого по твоим словам началась история 🚤 Honda и Связи 🤙. Это ваш настоящий первый день.', 'tag': 'Начало истории', 'symbol': '🚤🤙'},
 {'date': '09.09.2026 · 08:06', 'title': 'Первое сообщение в чате', 'text': 'Диана написала: «Доброе утречко! Глеб, а где находится аудитория кн. 2-314?»', 'tag': 'Первый диалог', 'symbol': '💬'},
 {'date': '27.10.2026', 'title': 'Появляется забота', 'text': '«Только теплее одевайся, там холодно» — обычная фраза, в которой уже слышно внимание друг к другу.', 'tag': 'Тёплый момент', 'symbol': '🧣'},
 {'date': '29.10.2026', 'title': '«Рада видеть своих зайцев»', 'text': 'Диана так написала, когда вы обменивались фотографиями и впечатлениями.', 'tag': 'Свои люди', 'symbol': '🐰'},
 {'date': '02.11.2026 · 00:09', 'title': 'Разговоры после полуночи', 'text': '«Спишь?» — и дальше разговор о сериале, любопытстве и том, что пора отдыхать.', 'tag': 'Ночная переписка', 'symbol': '🌙'},
 {'date': '06.11.2026', 'title': 'Появляется ваша «Связь»', 'text': 'В переписке уже звучит фирменное: «Всё давай связь) 🤙».', 'tag': 'Ваша традиция', 'symbol': '🤙'},
 {'date': '28–29.11.2026', 'title': 'Дружба названа прямо', 'text': 'Глеб пишет, что готов выслушать и поддержать, а затем прямо говорит: «Ты мне интересна как человек, как друг…».', 'tag': 'Близкая дружба', 'symbol': '🫶'},
 {'date': '01.12.2026', 'title': '«Подруга дней моих суровых»', 'text': 'Ещё одна фраза из переписки, которая уже звучит как часть вашего общего словаря.', 'tag': 'Продолжение истории', 'symbol': '🎀'}
]
QUOTE_GROUPS = [{'title': 'Тёплые слова', 'intro': 'Иногда забота звучит совсем просто — и именно поэтому запоминается. ♡', 'quotes': [{'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Считай что мне всегда по пути', 'date': '10 ноября 2026 · 17:06', 'shortdate': '10.11', 'rawdate': '10.11.2026 17:06:09 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Это миииилооо🥺 Я даже не знаю как на это реагировать 😅', 'date': '10 ноября 2026 · 17:19', 'shortdate': '10.11', 'rawdate': '10.11.2026 17:19:14 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Я всегда тебя выслушаю потому что мне интересно', 'date': '28 ноября 2026 · 18:52', 'shortdate': '28.11', 'rawdate': '28.11.2026 18:52:16 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Я всегда готов тебя выслушать и поддержать', 'date': '28 ноября 2026 · 18:53', 'shortdate': '28.11', 'rawdate': '28.11.2026 18:53:43 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Ты мне интересна как человек как друг я за тебя по-дружески переживаю и хочу чтобы у тебя все было хорошо', 'date': '29 ноября 2026 · 00:19', 'shortdate': '29.11', 'rawdate': '29.11.2026 00:19:41 GMT+03:00'}]}, {'title': 'О чём хочется помнить', 'intro': 'Настоящие слова из разговоров, в которых слышно ваше внимание друг к другу. 💗', 'quotes': [{'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Это все мило. А смешно, так как меня забавляет такой интерес к моей жизни, хотя она совершенно обычная', 'date': '29 ноября 2026 · 00:16', 'shortdate': '29.11', 'rawdate': '29.11.2026 00:16:15 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Ладно с тобой я готов говорить в любое время когда ты свободна', 'date': '29 ноября 2026 · 00:31', 'shortdate': '29.11', 'rawdate': '29.11.2026 00:31:43 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Когда с тобой на следующей неделе можно будет поболтать министр ты мой )', 'date': '29 ноября 2026 · 00:29', 'shortdate': '29.11', 'rawdate': '29.11.2026 00:29:13 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Я рада за тебя!', 'date': '30 ноября 2026 · 12:31', 'shortdate': '30.11', 'rawdate': '30.11.2026 12:31:20 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Я ж бы по-любому была на связи', 'date': '1 декабря 2026 · 13:26', 'shortdate': '01.12', 'rawdate': '01.12.2026 13:26:50 GMT+03:00'}]}, {'title': 'Ночные пожелания', 'intro': 'Несколько коротких сообщений, которые делают конец дня чуточку теплее. 🌙', 'quotes': [{'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Спокойной ночи)', 'date': '22 ноября 2026 · 23:54', 'shortdate': '22.11', 'rawdate': '22.11.2026 23:54:40 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Сладких снов)', 'date': '22 ноября 2026 · 23:55', 'shortdate': '22.11', 'rawdate': '22.11.2026 23:55:11 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Спокойной ночи и сладких сновидений ✨', 'date': '22 ноября 2026 · 23:55', 'shortdate': '22.11', 'rawdate': '22.11.2026 23:55:20 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Спокойной ночи ✨', 'date': '25 ноября 2026 · 23:10', 'shortdate': '25.11', 'rawdate': '25.11.2026 23:10:05 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Спокойной ночи сладких снов до завтра)', 'date': '29 ноября 2026 · 01:18', 'shortdate': '29.11', 'rawdate': '29.11.2026 01:18:00 GMT+03:00'}]}, {'title': 'Ещё немного нежности', 'intro': 'Пожелания, сердечки и маленькие знаки внимания — всё настоящее. ✨', 'quotes': [{'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Сладких снов ✨', 'date': '29 ноября 2026 · 01:18', 'shortdate': '29.11', 'rawdate': '29.11.2026 01:18:26 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Сладких снов)', 'date': '29 ноября 2026 · 01:19', 'shortdate': '29.11', 'rawdate': '29.11.2026 01:19:11 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': '🥰🤗', 'date': '29 ноября 2026 · 01:19', 'shortdate': '29.11', 'rawdate': '29.11.2026 01:19:20 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Доброе утро)', 'date': '30 ноября 2026 · 08:50', 'shortdate': '30.11', 'rawdate': '30.11.2026 08:50:57 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Приятного аппетита барыня', 'date': '30 ноября 2026 · 12:52', 'shortdate': '30.11', 'rawdate': '30.11.2026 12:52:26 GMT+03:00'}]}, {'title': 'Фирменная связь', 'intro': 'Похоже, у вас появилось собственное короткое приветствие и прощание. 🤙', 'quotes': [{'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Завтра связь 🤙', 'date': '6 ноября 2026 · 18:52', 'shortdate': '06.11', 'rawdate': '06.11.2026 18:52:19 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Всё давай связь) 🤙', 'date': '6 ноября 2026 · 19:26', 'shortdate': '06.11', 'rawdate': '06.11.2026 19:26:50 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Диааааныч связь', 'date': '12 ноября 2026 · 20:37', 'shortdate': '12.11', 'rawdate': '12.11.2026 20:37:16 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Связь-связь', 'date': '26 ноября 2026 · 20:29', 'shortdate': '26.11', 'rawdate': '26.11.2026 20:29:21 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Хорошо, связь)', 'date': '28 ноября 2026 · 18:55', 'shortdate': '28.11', 'rawdate': '28.11.2026 18:55:57 GMT+03:00'}]}, {'title': 'Связь-связь и ещё связь', 'intro': 'Иногда целая традиция помещается в одном коротком слове. И вы оба его понимаете. ♡', 'quotes': [{'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Все связь) 🤙', 'date': '28 ноября 2026 · 18:56', 'shortdate': '28.11', 'rawdate': '28.11.2026 18:56:16 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Вечером на созвоне)', 'date': '30 ноября 2026 · 12:33', 'shortdate': '30.11', 'rawdate': '30.11.2026 12:33:14 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Ага, связь)', 'date': '30 ноября 2026 · 12:33', 'shortdate': '30.11', 'rawdate': '30.11.2026 12:33:43 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Все давай связь)', 'date': '30 ноября 2026 · 12:33', 'shortdate': '30.11', 'rawdate': '30.11.2026 12:33:08 GMT+03:00'}]}, {'title': 'Милоты в ленту', 'intro': 'Милые видео, реакции и маленькие моменты, от которых хочется улыбнуться. 🎀', 'quotes': [{'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Ахахп, рада видеть своих зайцев)', 'date': '29 октября 2026 · 15:05', 'shortdate': '29.10', 'rawdate': '29.10.2026 15:05:27 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Милоты в ленту)', 'date': '3 ноября 2026 · 18:49', 'shortdate': '03.11', 'rawdate': '03.11.2026 18:49:04 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Ууууииииии, какой милашкинс 🥺🤧', 'date': '3 ноября 2026 · 18:50', 'shortdate': '03.11', 'rawdate': '03.11.2026 18:50:20 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Ещё раз тебе большое спасибо! 😊', 'date': '4 ноября 2026 · 15:09', 'shortdate': '04.11', 'rawdate': '04.11.2026 15:09:49 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Пожалуйста ❤️', 'date': '4 ноября 2026 · 15:11', 'shortdate': '04.11', 'rawdate': '04.11.2026 15:11:06 GMT+03:00'}]}, {'title': 'Ваши маленькие приколы', 'intro': 'Чуть-чуть юмора, чуть-чуть милоты и ваши собственные словечки. 🐰', 'quotes': [{'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Ахахп, смешнявка)', 'date': '29 ноября 2026 · 00:14', 'shortdate': '29.11', 'rawdate': '29.11.2026 00:14:23 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'А то я чучело любопытное', 'date': '29 ноября 2026 · 00:36', 'shortdate': '29.11', 'rawdate': '29.11.2026 00:36:29 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Это мило🥰', 'date': '29 ноября 2026 · 18:21', 'shortdate': '29.11', 'rawdate': '29.11.2026 18:21:32 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Мне скучно не бывает)', 'date': '30 ноября 2026 · 12:32', 'shortdate': '30.11', 'rawdate': '30.11.2026 12:32:07 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Подруга дней моих суровых', 'date': '1 декабря 2026 · 13:20', 'shortdate': '01.12', 'rawdate': '01.12.2026 13:20:59 GMT+03:00'}]}, {'title': 'Когда хочется поболтать', 'intro': 'Предложения созвониться — ещё одна небольшая традиция вашей дружбы. 🌙', 'quotes': [{'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Вечером созвонимся?', 'date': '17 ноября 2026 · 11:54', 'shortdate': '17.11', 'rawdate': '17.11.2026 11:54:44 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Как дела дружище?', 'date': '18 ноября 2026 · 21:25', 'shortdate': '18.11', 'rawdate': '18.11.2026 21:25:58 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Давай часика через полтора поболтаем, если у тебя желание есть.', 'date': '21 ноября 2026 · 19:58', 'shortdate': '21.11', 'rawdate': '21.11.2026 19:58:37 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Минут через 10 могу выйти на связь', 'date': '21 ноября 2026 · 22:51', 'shortdate': '21.11', 'rawdate': '21.11.2026 22:51:03 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Чем на 20 минут созвониться)', 'date': '26 ноября 2026 · 20:01', 'shortdate': '26.11', 'rawdate': '26.11.2026 20:01:56 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Созвонимся не надолго 😜', 'date': '27 ноября 2026 · 18:39', 'shortdate': '27.11', 'rawdate': '27.11.2026 18:39:25 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Хорошо, я свободна буду, так что можем созвониться)', 'date': '27 ноября 2026 · 18:41', 'shortdate': '27.11', 'rawdate': '27.11.2026 18:41:28 GMT+03:00'}]}, {'title': 'Маленькие знаки внимания', 'intro': 'Обычные слова из обычного дня тоже становятся частью общей истории. 💌', 'quotes': [{'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Спасибо ❤️🤝', 'date': '29 октября 2026 · 16:10', 'shortdate': '29.10', 'rawdate': '29.10.2026 16:10:54 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'обращайся дружище', 'date': '25 ноября 2026 · 22:03', 'shortdate': '25.11', 'rawdate': '25.11.2026 22:03:36 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'приятно слышать)', 'date': '25 ноября 2026 · 22:05', 'shortdate': '25.11', 'rawdate': '25.11.2026 22:05:36 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'Поболтаем)', 'date': '30 ноября 2026 · 12:27', 'shortdate': '30.11', 'rawdate': '30.11.2026 12:27:46 GMT+03:00'}, {'author': 'Связь', 'raw_author': 'Диана связь 🤙', 'text': 'Приятного аппетита)', 'date': '1 декабря 2026 · 11:31', 'shortdate': '01.12', 'rawdate': '01.12.2026 11:31:37 GMT+03:00'}, {'author': 'Honda', 'raw_author': 'Глеб Касьянюк', 'text': 'К концу третьей пары напиши подруга)', 'date': '1 декабря 2026 · 13:20', 'shortdate': '01.12', 'rawdate': '01.12.2026 13:20:44 GMT+03:00'}]}]
DICTIONARY_DATA = json.loads(r"""{"project":"НА СВЯЗИ — Honda × Связь","source":"Telegram export 2026-12-01","design_direction":"Встроенный стиль основного проекта: нежно-розовая, кремовая и лавандовая палитра, шрифты и скруглённые карточки НА СВЯЗИ, мягкие тени, сердечки и фирменные символы 🚤 Honda × Связь 🤙.","placement":"4 новых слайда вставить в перемешку с существующими слайдами переписки внутри диапазона исходных слайдов 8–17. Существующие слайды не редактировать и не удалять.","slides":[{"type":"intro","title":"Словарь вашей дружбы","subtitle":"Маленькие слова, по которым сразу узнаёшь своих","note":"Необычные словечки, короткие сигналы и маленькие ритуалы, собранные из настоящей переписки.","mark":"🚤 × 🤙","page":"01"},{"type":"signals","title":"Короткие сигналы","subtitle":"Иногда одного слова вполне достаточно","page":"02","entries":[{"word":"ОКИ)","count":"29 сообщений","meaning":"Короткое «понял / договорились / принято». Одно из самых частых коротких подтверждений в переписке.","voices":"Глеб — 23 · Диана — 6","examples":[{"author":"Honda 🚤","date":"03.11.2026 · 19:01","text":"Оки)"},{"author":"Связь 🤙","date":"06.11.2026 · 19:29","text":"Оки)"}],"source_ids":["message42018","message42413"]},{"word":"КУКУ","count":"7 сообщений","meaning":"Ненавязчиво проверить связь: «ты тут?» — но по-вашему, с улыбкой.","voices":"Глеб — 6 · Диана — 1","examples":[{"author":"Honda 🚤","date":"25.11.2026 · 22:18","text":"куку) ты де потерялся)"},{"author":"Связь 🤙","date":"25.11.2026 · 22:20","text":"куку) ты де потерялся)"}],"source_ids":["message44273","message44278"]},{"word":"СВЯЯЯЯЯЗЬ","count":"8 сообщений","meaning":"Растянутое, игривое обращение к Связи. В этой переписке слово само стало маленьким приветствием.","voices":"Глеб — 7 · Диана — 1","examples":[{"author":"Honda 🚤","date":"25.11.2026 · 22:19","text":"свяяяяязь))))"},{"author":"Связь 🤙","date":"25.11.2026 · 22:20","text":"свяяяяязь))))"}],"source_ids":["message44274","message44279"]}]},{"type":"reactions","title":"Фирменные реакции","subtitle":"По одному слову — и уже понятно настроение","page":"03","entries":[{"word":"АХАХП","count":"38 сообщений","meaning":"Фирменная реакция Дианы — короткая, узнаваемая и очень частая.","voices":"Диана 🤙 — 38","examples":[{"author":"Связь 🤙","date":"29.10.2026 · 15:05","text":"Ахахп, рада видеть своих зайцев)"}],"source_ids":["message41541"]},{"word":"ПРИКОЛДЭС","count":"2 сообщения","meaning":"Редкое, но очень характерное слово для реакции на неожиданный поворот.","voices":"Диана 🤙 — 2","examples":[{"author":"Связь 🤙","date":"23.10.2026 · 15:58","text":"Приколдэс"},{"author":"Связь 🤙","date":"22.11.2026 · 23:49","text":"Приколдэс"}],"source_ids":["message41194","message43797"]},{"word":"ХОРОШО-ХОРОШО","count":"7 сообщений","meaning":"Мягкое двойное подтверждение — будто согласие с маленькой улыбкой.","voices":"Диана 🤙 — 7","examples":[{"author":"Связь 🤙","date":"17.11.2026 · 20:35","text":"Хорошо-хорошо"},{"author":"Связь 🤙","date":"26.11.2026 · 20:00","text":"Хорошо-хорошо. Тогда пока заполню бумажки. Жонглирую делами как в цирке"}],"source_ids":["message43317","message44420"]},{"word":"СПАСИБКИ","count":"3 сообщения","meaning":"Тёплое короткое спасибо, которое встречается у вас обоих.","voices":"Глеб — 1 · Диана — 2","examples":[{"author":"Связь 🤙","date":"20.11.2026 · 22:43","text":"Спасибки"},{"author":"Honda 🚤","date":"21.11.2026 · 13:07","text":"Спасибки"}],"source_ids":["message43580","message43617"]}]},{"type":"rituals","title":"Маленькие ритуалы","subtitle":"То, что повторяется и становится своим","page":"04","entries":[{"word":"ДОБРОЕ УТРЕЧКО","count":"5 сообщений","meaning":"Утреннее приветствие, которое со временем стало общим: его пишут оба.","voices":"Диана — 4 · Глеб — 1","examples":[{"author":"Honda 🚤","date":"01.12.2026 · 08:54","text":"Доброе утречко) 👁️👅👁️"},{"author":"Связь 🤙","date":"01.12.2026 · 08:58","text":"Доброе утречко"}],"source_ids":["message45008","message45012"]},{"word":"КРУЖОЧЕК","count":"9 упоминаний","meaning":"Небольшое видео-сообщение, которое вы регулярно просите друг у друга и обещаете записать.","voices":"Глеб — 7 · Диана — 2","examples":[{"author":"Honda 🚤","date":"03.11.2026 · 07:20","text":"Ну-ка запиши кружочек утренний)"},{"author":"Связь 🤙","date":"29.11.2026 · 00:21","text":"Усё добра, не турбуйся. Кружочек запишу"}],"source_ids":["message41930","message44598"]},{"word":"ПОДКЛЮЧУСЬ","count":"7 сообщений","meaning":"Маленькое обещание вернуться в разговор после дел. Все найденные употребления — от Дианы.","voices":"Диана 🤙 — 7","examples":[{"author":"Связь 🤙","date":"11.11.2026 · 19:12","text":"В душ схожу и подключусь"},{"author":"Связь 🤙","date":"19.11.2026 · 21:09","text":"5 минут и подключусь"}],"source_ids":["message42814","message43477"]},{"word":"СПОКОЙНОЙ НОЧИ","count":"8 сообщений","meaning":"Взаимные пожелания спокойной ночи и сладких снов — небольшой вечерний ритуал.","voices":"Глеб и Диана","examples":[{"author":"Honda 🚤","date":"22.11.2026 · 23:55","text":"Сладких снов)"},{"author":"Связь 🤙","date":"22.11.2026 · 23:55","text":"Спокойной ночи и сладких сновидений ✨"}],"source_ids":["message43819","message43820"],"note":"В экспорте эта формула встречается в 8 сообщениях у обоих."}]}]}""")

ACHIEVEMENTS = [
 {"icon":"🌷","title":"Начало истории","short":"01 сентября 2026","detail":"В этот день познакомились 🚤 Honda и Связь 🤙. Это первая точка вашей общей истории."},
 {"icon":"🔥","title":"Огонёк вместе","short":"44 дня на скриншоте","detail":"На присланном скриншоте TikTok огонёк отмечен как 44 дня. Пусть ваша традиция продолжается."},
 {"icon":"🌙","title":"Ночные разговоры","short":"13 ссылок Google Meet","detail":"В чате Telegram обнаружено 13 ссылок Google Meet — маленькие следы ваших разговоров."},
 {"icon":"🎙️","title":"Голосовые сообщения","short":"98 по счётчику профиля","detail":"На присланном скриншоте профиля Telegram указано 98 голосовых сообщений."},
 {"icon":"💌","title":"Большая переписка","short":"1 690 сообщений","detail":"Столько элементов переписки содержится в предоставленных страницах чата Telegram."},
 {"icon":"🤙","title":"Фирменная связь","short":"58 упоминаний слова","detail":"Слово «связь» встретилось в текстовой переписке 58 раз."},
 {"icon":"📸","title":"Альбом Дианы","short":"21 выбранная фотография","detail":"В эту версию сайта включены 21 выбранная фотография Дианы из присланных материалов."},
]
PAGE = r'''
<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#fff4f8"><meta name="description" content="НА СВЯЗИ — интерактивная история дружбы Honda и Связи. Наша дружба продолжается и никогда не закончится.">
<title>НА СВЯЗИ — Honda × Связь</title>
<style>
:root{--pink:#f5c5d8;--pink2:#e7a5c1;--deep:#b66e91;--ink:#76576a;--muted:#a8899b;--cream:#fffaf5;--lav:#eee8fa;--mint:#e7f2eb;--line:#f0d8e4;--white:#fff;--shadow:0 15px 40px rgba(183,112,146,.13);--radius:28px}
*{box-sizing:border-box}html,body{margin:0;width:100%;height:100%;overflow:hidden}body{font-family:'Trebuchet MS',Arial,sans-serif;color:var(--ink);background:#fffaf7;background-image:radial-gradient(rgba(222,160,185,.13) .8px,transparent .8px);background-size:18px 18px}body.night{background:#241f2d;color:#eee0eb}body.night .slide{background:linear-gradient(145deg,#292331 0%,#34293a 60%,#30283e 100%);color:#f2dfe9}body.night .section-head h2,body.night .hero h1,body.night .future h2{color:#f0cadd}body.night .section-head p,body.night .hero-copy,body.night .future p{color:#c9afbf}body.night .time-card,body.night .stat-card,body.night .chat-card,body.night .night-widget,body.night .game-box,body.night .secret-box,body.night .achievement-card{background:rgba(61,49,68,.96);border-color:rgba(255,255,255,.12);color:#f2dfe9}body.night .time-card h3,body.night .stat-label,body.night .chat-text,body.night .achievement-card strong{color:#f1d5e4}body.night .chat-head span,body.night .time-card p,body.night .stat-note{color:#c2a8b8}body.night .counter,body.night .top-btn,body.night .brand,body.night .controls{background:rgba(60,48,68,.9);border-color:rgba(255,255,255,.14)}button{font:inherit;cursor:pointer}button:focus-visible{outline:3px solid #d88dae;outline-offset:3px}
#progress{position:fixed;z-index:1000;left:0;top:0;width:100%;height:4px;background:#f2dce6}#progress span{display:block;width:0;height:100%;background:linear-gradient(90deg,#e7a5bf,#b8a5dc);transition:width .25s}
.topbar{position:fixed;z-index:100;top:13px;left:18px;right:18px;display:flex;align-items:center;justify-content:space-between;pointer-events:none}.brand,.top-actions,.counter{pointer-events:auto}.brand{display:flex;align-items:center;gap:10px;border:1px solid rgba(240,213,225,.9);background:rgba(255,255,255,.82);backdrop-filter:blur(12px);padding:8px 13px;border-radius:20px;box-shadow:0 5px 20px rgba(178,119,150,.08);color:var(--deep);font-weight:900;letter-spacing:.04em}.brand-mark{display:grid;place-items:center;width:34px;height:34px;border-radius:12px;background:linear-gradient(140deg,#ffe4ee,#eee5fa);font-size:21px}.brand small{display:block;font-size:9px;color:#b38a9e;letter-spacing:.1em;margin-top:3px}.top-actions{display:flex;align-items:center;gap:8px}.counter,.top-btn{border:1px solid rgba(240,213,225,.9);background:rgba(255,255,255,.84);backdrop-filter:blur(12px);color:var(--deep);border-radius:16px;padding:10px 13px;font-size:12px;font-weight:800;box-shadow:0 5px 20px rgba(178,119,150,.08)}.top-btn{width:42px;height:42px;padding:0;font-size:18px}
.deck{position:fixed;inset:0;overflow-y:auto;overflow-x:hidden;scroll-snap-type:y mandatory;scroll-behavior:smooth;overscroll-behavior-y:contain;scrollbar-width:none}.deck::-webkit-scrollbar,.slide::-webkit-scrollbar{display:none}.slide{height:100vh;height:100svh;min-height:100svh;width:100%;scroll-snap-align:start;scroll-snap-stop:always;position:relative;display:flex;flex-direction:column;justify-content:center;align-items:center;overflow-y:auto;overflow-x:hidden;scrollbar-width:none;padding:76px 24px 102px;background:linear-gradient(145deg,#fffaf7 0%,#fff5f8 56%,#f8f3fc 100%);isolation:isolate}.slide:nth-child(3n){background:linear-gradient(145deg,#fffaf5,#fff0f6 55%,#f3effb)}.slide:nth-child(3n+2){background:linear-gradient(145deg,#fffaf8,#f7f1fb 60%,#fff2f7)}.slide:before,.slide:after{content:'✦';position:absolute;z-index:-1;color:#e5b3c9;opacity:.34;font-size:23px;pointer-events:none}.slide:before{top:14%;left:5%;animation:twinkle 3s infinite}.slide:after{right:7%;bottom:16%;font-size:30px;animation:twinkle 3.8s infinite -1s}@keyframes twinkle{50%{opacity:.8;transform:scale(1.25) rotate(25deg)}}
.slide-inner{width:min(1120px,100%);margin:auto;position:relative;z-index:1}.slide.is-active .slide-inner{animation:appear .5s ease both}@keyframes appear{from{opacity:.35;transform:translateY(12px) scale(.99)}to{opacity:1;transform:none}}
.eyebrow{display:inline-flex;align-items:center;gap:8px;border:1px solid #f0d8e4;background:rgba(255,255,255,.72);padding:9px 14px;border-radius:50px;color:#b57a98;font-size:11px;font-weight:900;letter-spacing:.04em}.hero-grid{display:grid;grid-template-columns:1.04fr .96fr;gap:35px;align-items:center}.hero h1{font-family:Georgia,'Times New Roman',serif;color:#9e607e;font-size:clamp(39px,5.6vw,72px);line-height:1.04;letter-spacing:-.04em;margin:22px 0 16px}.hero h1 em{display:block;color:#d783a7;font-style:normal}.hero-sub{font-family:Georgia,serif;font-size:25px;color:#b17d96;margin:0 0 14px}.hero-copy{max-width:530px;color:var(--muted);font-size:15px;line-height:1.8}.hero-note{font-size:12px;color:#b99aaa;margin-top:18px}.btn{border:0;border-radius:999px;padding:14px 22px;background:linear-gradient(135deg,#e9a1bd,#cf83a6);color:#fff;font-weight:900;box-shadow:0 10px 24px rgba(211,132,167,.27);transition:.22s}.btn:hover{transform:translateY(-3px);box-shadow:0 15px 28px rgba(211,132,167,.34)}.btn.soft{background:#fff;border:1px solid var(--line);color:#b27693;box-shadow:none}.btn.small{padding:10px 16px;font-size:12px}.hero-photos{height:min(58vh,470px);position:relative;display:grid;place-items:center}.hero-blob{position:absolute;width:min(34vw,360px);height:min(34vw,360px);border-radius:46% 54% 60% 40%/47% 42% 58% 53%;background:linear-gradient(145deg,#fae4ed,#eee5fa);transform:rotate(-8deg);box-shadow:inset 0 0 0 1px rgba(255,255,255,.7)}.polaroid{position:absolute;padding:9px 9px 34px;background:white;border-radius:5px;box-shadow:0 15px 34px rgba(133,94,117,.2);width:clamp(130px,16vw,185px)}.polaroid img{width:100%;height:clamp(150px,22vh,210px);object-fit:cover;display:block}.polaroid span{position:absolute;bottom:9px;left:7px;right:7px;text-align:center;font-family:Georgia,serif;font-size:12px;color:#987184}.polaroid.one{top:3%;left:8%;transform:rotate(-10deg)}.polaroid.two{top:12%;right:5%;transform:rotate(9deg);width:clamp(125px,14vw,165px)}.polaroid.two img{height:clamp(140px,20vh,188px)}.polaroid.three{bottom:1%;left:30%;transform:rotate(5deg);width:clamp(130px,15vw,176px)}.polaroid.three img{height:clamp(140px,20vh,188px)}.sticker{position:absolute;z-index:3;font-size:32px;animation:floaty 4s ease-in-out infinite;filter:drop-shadow(0 5px 7px rgba(170,110,140,.15))}.sticker.a{top:3%;right:23%}.sticker.b{bottom:9%;right:4%;animation-delay:-2s}@keyframes floaty{50%{transform:translateY(-10px) rotate(6deg)}}
.section-head{text-align:center;max-width:760px;margin:0 auto 24px}.section-kicker{color:#c487a3;font-size:10px;font-weight:900;letter-spacing:.14em;text-transform:uppercase;margin-bottom:9px}.section-head h2{font-family:Georgia,'Times New Roman',serif;font-size:clamp(27px,3.8vw,43px);line-height:1.12;color:#9e607e;margin:0 0 10px}.section-head p{line-height:1.7;color:var(--muted);font-size:13px;margin:0}.slide-footnote{text-align:center;color:#b89aa9;font-size:10px;margin-top:14px}
.timeline-row{display:grid;grid-template-columns:repeat(4,1fr);gap:13px}.time-card{position:relative;background:rgba(255,255,255,.89);border:1px solid var(--line);border-radius:22px;padding:18px 16px;box-shadow:var(--shadow);min-height:190px}.time-date{font-size:10px;font-weight:900;letter-spacing:.06em;color:#c17d9b}.time-card h3{font-family:Georgia,serif;font-size:18px;color:#986681;margin:12px 0 8px;line-height:1.2}.time-card p{font-size:12px;line-height:1.6;color:var(--muted);margin:0}.time-tag{display:inline-block;margin-top:12px;padding:6px 9px;border-radius:20px;background:#fff0f5;color:#b67894;font-size:9px;font-weight:800}
.stats-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:13px}.stat-card{position:relative;overflow:hidden;padding:18px 20px;border:1px solid var(--line);border-radius:23px;background:rgba(255,255,255,.9);box-shadow:var(--shadow);min-height:140px}.stat-icon{width:38px;height:38px;border-radius:13px;background:#fff0f5;display:grid;place-items:center;font-size:20px;margin-bottom:12px}.stat-number{font-family:Georgia,serif;font-size:37px;color:#c77d9d;font-weight:700;line-height:1}.stat-label{font-size:12px;font-weight:900;color:#8f647a;margin-top:8px}.stat-note{font-size:10px;color:var(--muted);margin-top:5px;line-height:1.4}.stats-foot{text-align:center;color:var(--muted);font-size:10px;line-height:1.6;margin:13px auto 0}
.night-scene{border:1px solid #e6d9ee;border-radius:30px;background:linear-gradient(135deg,#f0eafa,#ffe9f1);padding:28px;display:grid;grid-template-columns:1fr .8fr;gap:28px;align-items:center;box-shadow:var(--shadow)}.night-scene h3{font-family:Georgia,serif;font-size:clamp(26px,3vw,34px);color:#8d6a9c;line-height:1.2;margin-bottom:10px}.night-scene p{color:#987d9e;line-height:1.7;font-size:13px}.night-widget{background:rgba(255,255,255,.77);border:1px solid white;border-radius:24px;padding:18px;text-align:center;box-shadow:0 15px 35px rgba(127,99,150,.13)}.moon{font-size:53px;display:block;animation:floaty 4s infinite}.stars{font-size:17px;letter-spacing:13px;color:#c19dd8;margin:4px 0 10px}.night-widget strong{display:block;font-family:Georgia,serif;font-size:32px;color:#9972aa}.night-widget small{display:block;font-size:10px;color:#a38cab;margin:5px 0 14px}
.carousel-shell{position:relative}.carousel-track{display:flex;gap:17px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;padding:12px 4px 20px;scrollbar-width:none}.carousel-track::-webkit-scrollbar{display:none}.photo-card{flex:0 0 calc((100% - 34px)/3);max-width:calc((100% - 34px)/3);border:0;text-align:left;background:#fff;padding:9px 9px 36px;border-radius:8px;box-shadow:0 10px 24px rgba(140,98,120,.15);position:relative;transform:rotate(var(--tilt));transition:.25s;scroll-snap-align:center}.photo-card:hover{z-index:2;transform:rotate(0) translateY(-5px)}.photo-card img{width:100%;height:min(42vh,310px);object-fit:cover;display:block;background:#f4e3eb;border-radius:3px}.photo-card span{position:absolute;left:7px;right:7px;bottom:10px;text-align:center;color:#99778a;font-family:Georgia,serif;font-size:12px}.video-card{flex:0 0 calc((100% - 34px)/3);max-width:calc((100% - 34px)/3);border:1px solid var(--line);border-radius:20px;overflow:hidden;background:rgba(255,255,255,.93);padding:0;text-align:left;box-shadow:var(--shadow);transition:.25s;scroll-snap-align:center}.video-thumb{height:min(40vh,285px);position:relative;overflow:hidden;background:#eee}.video-thumb img{width:100%;height:100%;object-fit:cover;display:block}.play{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:48px;height:48px;border-radius:50%;background:rgba(255,255,255,.9);display:grid;place-items:center;color:#c47898;font-size:18px}.video-info{padding:11px 13px}.video-info strong{display:block;font-family:Georgia,serif;font-size:15px;color:#93677f}.video-info span{display:block;font-size:10px;color:var(--muted);line-height:1.5;margin-top:5px}.carousel-controls{display:flex;justify-content:center;gap:10px}.carousel-controls button{border:1px solid var(--line);border-radius:50%;width:40px;height:40px;background:white;color:#bd7a9a;font-size:19px;box-shadow:0 6px 15px rgba(190,130,157,.1)}
.chat-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:11px 14px}.chat-card{position:relative;border:1px solid var(--line);border-radius:19px;padding:12px 14px;background:rgba(255,255,255,.94);box-shadow:0 7px 20px rgba(183,112,146,.08);min-height:78px}.chat-card.from-honda{border-top-left-radius:7px;background:linear-gradient(145deg,#fff,#fff6f9)}.chat-card.from-svyaz{border-top-right-radius:7px;background:linear-gradient(145deg,#fff,#f8f4fd)}.chat-head{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px}.chat-head b{font-size:10px;color:#bf7c9c}.chat-head span{font-size:9px;color:#bba2b0;white-space:nowrap}.chat-text{font-family:Georgia,serif;font-size:clamp(13px,1.3vw,17px);line-height:1.4;color:#79586c;overflow-wrap:anywhere}.chat-spark{position:absolute;right:9px;bottom:5px;color:#e1adc4;font-size:11px;opacity:.8}.quote-inner .section-head{margin-bottom:18px}
.achievement-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:13px}.achievement-card{border:1px solid var(--line);border-radius:21px;background:rgba(255,255,255,.93);padding:18px;text-align:center;box-shadow:var(--shadow);color:var(--ink);transition:.2s;min-height:145px}.achievement-card:hover{transform:translateY(-4px)}.achievement-icon{display:block;font-size:33px;margin-bottom:7px}.achievement-card strong{display:block;font-family:Georgia,serif;font-size:17px;color:#986681}.achievement-card small{display:block;font-size:10px;color:#c184a0;margin-top:5px;font-weight:800}.achievement-detail{display:none;margin-top:9px;padding-top:9px;border-top:1px dashed #e8c9d8;color:var(--muted);font-size:11px;line-height:1.5}.achievement-card.open .achievement-detail{display:block}
.game-box{max-width:760px;margin:auto;background:rgba(255,255,255,.9);border:1px solid var(--line);border-radius:26px;padding:22px;box-shadow:var(--shadow)}.game-step{font-size:10px;color:#bd7a9a;font-weight:900;letter-spacing:.1em}.game-question{font-family:Georgia,serif;font-size:clamp(21px,3vw,30px);color:#95647f;margin:13px 0 17px}.answers{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}.answer{border:1px solid var(--line);background:#fff7fa;color:#946982;border-radius:16px;padding:12px 15px;text-align:left;font-weight:700;font-size:13px}.answer.correct{background:#e8f4eb;border-color:#bad9c3;color:#52785d}.answer.wrong{background:#fff0f0;border-color:#efc5c5;color:#a56c6c}.game-feedback{min-height:24px;font-size:12px;color:#b47795;margin-top:12px}.game-dots{display:flex;gap:6px;margin-top:12px}.game-dots i{width:8px;height:8px;border-radius:50%;background:#ead9e2}.game-dots i.active{background:#d58eae}
.secret-box{max-width:760px;margin:auto;border:1px solid var(--line);border-radius:26px;background:rgba(255,255,255,.88);padding:25px;box-shadow:var(--shadow);text-align:center}.secret-hearts{display:flex;justify-content:center;gap:19px;flex-wrap:wrap;margin:15px 0}.secret-heart{border:1px dashed #e7b5ca;background:#fff5f9;color:#d38cac;border-radius:20px;width:82px;height:82px;font-size:32px;transition:.2s}.secret-heart.found{background:#fbe2ec;transform:scale(1.08);border-style:solid}.secret-result{font-family:Georgia,serif;color:#af7694;font-size:16px;min-height:25px}
.letter-area{max-width:730px;margin:auto;text-align:center}.envelope{position:relative;width:min(500px,90%);height:255px;margin:22px auto 18px;cursor:pointer;perspective:900px}.envelope-back{position:absolute;inset:0;border-radius:18px;background:linear-gradient(145deg,#efb7ce,#d99ab9);box-shadow:0 18px 35px rgba(181,112,145,.2)}.envelope-flap{position:absolute;z-index:3;left:0;right:0;top:0;height:58%;background:#f6cbdc;clip-path:polygon(0 0,100% 0,50% 100%);transform-origin:top;transition:transform .65s;filter:drop-shadow(0 4px 2px rgba(150,90,120,.08))}.envelope-heart{position:absolute;z-index:4;left:50%;top:42%;transform:translate(-50%,-50%);font-size:40px;transition:.4s}.envelope.open .envelope-flap{transform:rotateX(180deg);z-index:1}.envelope.open .envelope-heart{opacity:0}.letter-content{display:none;max-width:560px;margin:14px auto 0;padding:24px 27px;background:#fffaf0;border:1px solid #f2dfbe;border-radius:16px;box-shadow:0 12px 28px rgba(145,111,88,.13);text-align:left;color:#806a62;font-family:Georgia,serif;line-height:1.8;font-size:14px;white-space:pre-line}.letter-content.open{display:block;animation:letterUp .5s ease}@keyframes letterUp{from{opacity:0;transform:translateY(15px)}to{opacity:1;transform:none}}.sign{display:block;text-align:right;font-size:18px;color:#bd7899;margin-top:15px}
.future{text-align:center;max-width:850px;margin:auto}.infinity{display:block;font-size:clamp(75px,13vw,135px);line-height:1;color:#d99bb8;margin:7px 0}.future h2{font-family:Georgia,serif;font-size:clamp(31px,5vw,56px);line-height:1.12;color:#a25e80;margin:12px 0}.future p{font-size:15px;line-height:1.8;color:var(--muted);max-width:650px;margin:0 auto 20px}.footer-brand{color:#c17d9b;font-weight:900;letter-spacing:.05em;margin-top:22px;font-size:12px}
.controls{position:fixed;z-index:120;left:50%;bottom:16px;transform:translateX(-50%);display:flex;align-items:center;gap:9px;padding:7px 9px;border:1px solid rgba(239,215,226,.92);background:rgba(255,255,255,.87);backdrop-filter:blur(14px);border-radius:22px;box-shadow:0 8px 24px rgba(178,119,150,.14)}.control-btn{border:0;border-radius:15px;background:#fff0f5;color:#b57593;width:43px;height:39px;font-size:19px}.control-btn.primary{width:auto;padding:0 17px;background:linear-gradient(135deg,#e9a1bd,#cf83a6);color:#fff;font-size:12px;font-weight:900}.control-btn:disabled{opacity:.35;cursor:not-allowed}.dots{position:fixed;z-index:110;right:15px;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;gap:7px}.dots button{border:0;width:7px;height:7px;border-radius:50%;padding:0;background:#e6c6d5;opacity:.7;transition:.2s}.dots button.active{height:22px;border-radius:8px;background:#cf88a8;opacity:1}.menu-panel{position:fixed;z-index:200;right:18px;top:67px;width:min(300px,calc(100% - 36px));max-height:75vh;overflow:auto;background:rgba(255,255,255,.97);border:1px solid var(--line);border-radius:22px;padding:12px;box-shadow:0 20px 55px rgba(145,97,122,.2);display:none}.menu-panel.open{display:block}.menu-panel button{display:flex;width:100%;align-items:center;gap:10px;border:0;background:transparent;color:#89647a;text-align:left;padding:11px;border-radius:13px;font-size:12px;font-weight:800}.menu-panel button:hover{background:#fff0f5}.heart-pop{position:fixed;z-index:900;pointer-events:none;font-size:clamp(14px,3vw,20px);line-height:1.1;max-width:30px;overflow:visible;animation:pop 1.15s ease-out forwards}@keyframes pop{to{opacity:0;transform:translate(var(--dx),-75px) scale(1.7) rotate(22deg)}}.toast{position:fixed;z-index:500;left:50%;bottom:82px;transform:translate(-50%,20px);padding:11px 17px;border-radius:30px;background:#91647e;color:#fff;font-size:12px;opacity:0;pointer-events:none;transition:.25s;max-width:90vw;text-align:center}.toast.show{opacity:1;transform:translate(-50%,0)}.modal{position:fixed;z-index:500;inset:0;background:rgba(45,34,46,.78);display:none;align-items:center;justify-content:center;padding:20px}.modal.open{display:flex}.modal-box{position:relative;max-width:min(900px,95vw);max-height:90vh;text-align:center}.modal-box img,.modal-box video{max-width:100%;max-height:78vh;border-radius:16px;box-shadow:0 20px 60px #19131f}.modal-caption{color:white;font-size:13px;margin-top:12px}.modal-close{position:absolute;top:-15px;right:-15px;border:0;background:white;color:#a66887;width:38px;height:38px;border-radius:50%;font-size:21px;z-index:3}.modal-arrow{border:0;background:rgba(255,255,255,.94);color:#a66887;border-radius:50%;width:42px;height:42px;font-size:20px;margin:0 7px}
@media(max-width:850px){.hero-grid{grid-template-columns:1fr;gap:0}.hero-copy{max-width:650px}.hero-photos{height:34vh;min-height:230px}.hero-blob{width:250px;height:250px}.polaroid{width:125px}.polaroid img{height:145px}.polaroid.two{width:120px}.polaroid.two img{height:135px}.polaroid.three{width:125px}.polaroid.three img{height:135px}.timeline-row{grid-template-columns:repeat(2,1fr)}.time-card{min-height:140px}.stats-grid{grid-template-columns:repeat(2,1fr)}.achievement-grid{grid-template-columns:repeat(2,1fr)}.video-card,.photo-card{flex-basis:calc((100% - 17px)/2);max-width:calc((100% - 17px)/2)}.dots{right:7px}.night-scene{padding:20px;gap:15px}}
@media(max-width:560px){.slide{justify-content:flex-start}.topbar{left:9px;right:9px;top:8px}.brand{padding:6px 9px;font-size:12px}.brand-mark{width:30px;height:30px}.brand small{font-size:8px}.counter{font-size:10px;padding:9px}.top-btn{width:37px;height:37px}.slide{padding:65px 15px 91px}.slide-inner{width:100%}.hero h1{font-size:clamp(34px,10vw,48px);margin:14px 0 10px}.hero-sub{font-size:20px;margin-bottom:7px}.hero-copy{font-size:13px;line-height:1.6;margin-bottom:14px}.hero-photos{height:32vh;min-height:205px}.hero-grid{gap:4px}.hero-blob{width:210px;height:210px}.polaroid{width:110px;padding:6px 6px 27px}.polaroid img{height:125px}.polaroid span{font-size:10px;bottom:7px}.polaroid.two{width:105px}.polaroid.two img{height:116px}.polaroid.three{width:110px}.polaroid.three img{height:125px}.section-head{margin-bottom:15px}.section-head h2{font-size:27px}.section-head p{font-size:11px;line-height:1.55}.timeline-row{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.time-card{padding:12px;min-height:0;border-radius:16px}.time-card h3{font-size:15px;margin:8px 0 5px}.time-card p{font-size:10px;line-height:1.4}.time-tag{display:none}.time-card{padding:10px}.time-card h3{font-size:14px}.time-card p{font-size:9px;line-height:1.32}.stats-grid{gap:8px}.stat-card{padding:12px;min-height:115px;border-radius:17px}.stat-icon{width:30px;height:30px;font-size:16px;margin-bottom:8px}.stat-number{font-size:29px}.stat-label{font-size:10px;margin-top:6px}.stat-note{font-size:9px}.stats-foot{font-size:9px}.night-scene{grid-template-columns:1fr;padding:16px;border-radius:22px;gap:10px}.night-scene h3{font-size:24px}.night-scene p{font-size:11px;line-height:1.5;margin-bottom:7px}.night-widget{padding:10px}.moon{font-size:36px}.stars{margin:2px 0 6px}.night-widget strong{font-size:25px}.night-widget small{margin:3px 0 7px}.carousel-track{gap:10px;padding:8px 2px 14px}.photo-card,.video-card{flex-basis:78%;max-width:78%}.photo-card img{height:38vh;max-height:290px}.video-thumb{height:37vh;max-height:270px}.chat-grid{grid-template-columns:1fr;gap:7px}.chat-card{padding:9px 11px;min-height:0;border-radius:14px}.chat-head{margin-bottom:3px}.chat-text{font-size:13px;line-height:1.32}.quote-inner .section-head{margin-bottom:11px}.slide-footnote{font-size:8px;margin-top:9px}.achievement-grid{gap:8px}.achievement-card{padding:12px;min-height:112px;border-radius:16px}.achievement-icon{font-size:26px;margin-bottom:4px}.achievement-card strong{font-size:14px}.achievement-card small{font-size:9px}.achievement-detail{font-size:9px}.game-box{padding:15px;border-radius:20px}.game-question{font-size:21px;margin:9px 0 12px}.answers{grid-template-columns:1fr;gap:7px}.answer{padding:10px 12px;font-size:12px}.secret-box{padding:17px}.secret-heart{width:64px;height:64px;font-size:26px}.envelope{height:195px}.letter-content{padding:18px;font-size:12px;line-height:1.65}.controls{bottom:9px;gap:6px;padding:6px}.control-btn{width:37px;height:36px}.control-btn.primary{padding:0 12px}.dots{display:none}.toast{bottom:69px;font-size:11px}}
@media(max-height:700px) and (min-width:561px){.slide{padding-top:62px;padding-bottom:75px}.section-head{margin-bottom:12px}.section-head h2{font-size:30px}.section-head p{font-size:11px}.time-card{min-height:145px;padding:13px}.chat-card{padding:9px 11px;min-height:68px}.chat-text{font-size:14px}.hero-photos{height:46vh}.polaroid img{height:140px}.polaroid.two img,.polaroid.three img{height:130px}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation-duration:.01ms!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}

/* Версия 3.0: более крупная типографика, аккуратные карточки чата и фирменный знак 🤙 */
.brand-mark{font-size:24px;min-width:36px}
.hero h1{font-size:clamp(43px,6vw,78px);max-width:760px;line-height:1.05}
.hero-copy{font-size:17px;line-height:1.85}
.hero-note{font-size:14px;line-height:1.6}
.eyebrow{font-size:13px}
.section-kicker{font-size:12px}
.section-head h2{font-size:clamp(30px,4vw,48px)}
.section-head p{font-size:15px;line-height:1.75}
.slide-footnote{font-size:12px;line-height:1.6}
.timeline-row{grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.time-card{min-height:180px;padding:18px}
.time-date{font-size:12px}
.time-card h3{font-size:19px}
.time-card p{font-size:14px;line-height:1.55}
.time-tag{font-size:11px}
.stats-grid{grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.stat-number{font-size:44px}
.stat-label{font-size:14px;line-height:1.35}
.stat-note{font-size:12px;line-height:1.5}
.stats-foot{font-size:12px;line-height:1.65}
.chat-grid{gap:15px 17px}
.chat-card{padding:18px 19px 15px;min-height:126px;border-radius:22px;box-shadow:0 12px 28px rgba(183,112,146,.11)}
.chat-card.from-honda{border-top-left-radius:7px}
.chat-card.from-svyaz{border-top-right-radius:7px}
.chat-head{margin-bottom:10px}
.quote-author{display:inline-flex;align-items:center;gap:8px}
.quote-avatar{width:30px;height:30px;display:grid;place-items:center;border-radius:11px;background:linear-gradient(140deg,#ffe4ee,#eee5fa);font-size:17px}
.chat-head b{font-size:14px;color:#b96f91}
.chat-head .quote-date{font-size:11px;color:#ad91a0}
.chat-text{font-family:Georgia,serif;font-size:clamp(16px,1.55vw,21px);line-height:1.55;color:#745468;padding:3px 4px 8px}
.chat-card-foot{display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgba(226,190,207,.5);padding-top:8px;color:#bd91a7;font-size:9px;letter-spacing:.12em;font-weight:900}
.chat-spark{position:static;color:#d18baa;font-size:17px;opacity:1}
.quote-inner .section-head{margin-bottom:22px}
.transition-inner{max-width:1080px}
.first-message-card{max-width:900px;margin:0 auto 17px;padding:21px 24px;border:1px solid #edcbdc;border-radius:24px;background:linear-gradient(135deg,#fff,#fff0f6);box-shadow:var(--shadow)}
.first-message-label{display:inline-block;margin-bottom:12px;padding:7px 12px;border-radius:99px;background:#fbe2ec;color:#b86f92;font-size:12px;font-weight:900}
.first-message-card .chat-head{margin-bottom:10px}
.first-message-card .chat-head b{font-size:15px}
.first-message-card .chat-head span{font-size:12px;color:#ad91a0}
.first-message-text{font-family:Georgia,serif;font-size:clamp(17px,1.8vw,22px);line-height:1.55;color:#745468}
.first-reply{margin-top:13px;padding:12px 15px;border-radius:15px;background:#f3eef9;color:#806789;font-size:15px;line-height:1.55}
.first-message-note{margin-top:10px;color:#a98d9e;font-size:12px;line-height:1.55}
.transition-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:13px}
.transition-card{padding:17px 18px;border:1px solid var(--line);border-radius:20px;background:rgba(255,255,255,.92);box-shadow:var(--shadow)}
.transition-date{font-size:11px;letter-spacing:.08em;font-weight:900;color:#c0809f}
.transition-emoji{font-size:27px;margin:8px 0}
.transition-card h3{font-family:Georgia,serif;font-size:19px;line-height:1.2;color:#986681;margin:0 0 8px}
.transition-card blockquote{margin:0 0 9px;padding:10px 12px;border-left:3px solid #dfa1bd;border-radius:0 12px 12px 0;background:#fff2f7;color:#815b72;font-family:Georgia,serif;font-size:15px;line-height:1.5}
.transition-card p{margin:0;color:var(--muted);font-size:13px;line-height:1.6}
.transition-conclusion{display:flex;align-items:flex-start;gap:13px;margin:15px auto 0;padding:16px 19px;border:1px solid #e8d9ef;border-radius:20px;background:linear-gradient(135deg,#f6effb,#fff1f6);max-width:1000px}
.transition-sign{font-size:27px;line-height:1.2}
.transition-conclusion b{display:block;color:#986681;font-size:15px;margin-bottom:5px}
.transition-conclusion p{margin:0;color:#957b92;font-size:13px;line-height:1.6}
.secret-heart{font-size:29px}
.secret-hint{color:var(--muted);font-size:13px;line-height:1.6}
.letter-content{max-width:720px;max-height:62svh;overflow:auto;padding:27px 30px;font-size:16px;line-height:1.8;overscroll-behavior:contain}
.envelope-heart{font-size:43px}
@media(max-width:850px){.timeline-row{grid-template-columns:repeat(2,minmax(0,1fr))}.stats-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.transition-grid{grid-template-columns:1fr}.transition-card{padding:15px 16px}.transition-card h3{font-size:20px}.transition-card p{font-size:14px}.transition-card blockquote{font-size:16px}}
@media(max-width:560px){
 .hero h1{font-size:clamp(35px,9vw,47px);line-height:1.08}
 .hero-copy{font-size:15px;line-height:1.7}
 .hero-note{font-size:13px}
 .eyebrow{font-size:11px}
 .section-head h2{font-size:clamp(27px,7vw,34px)}
 .section-head p{font-size:14px;line-height:1.65}
 .section-kicker{font-size:11px}
 .timeline-row{grid-template-columns:1fr;gap:10px}
 .time-card{padding:15px;min-height:0}
 .time-date{font-size:12px}
 .time-card h3{font-size:18px}
 .time-card p{font-size:13px;line-height:1.55}
 .time-tag{display:inline-block;font-size:10px}
 .stats-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:9px}
 .stat-card{padding:13px;min-height:124px}
 .stat-number{font-size:34px}
 .stat-label{font-size:12px;line-height:1.3}
 .stat-note{font-size:11px}
 .stats-foot{font-size:11px}
 .chat-grid{grid-template-columns:1fr;gap:10px}
 .chat-card{padding:15px 16px 13px;min-height:0;border-radius:18px}
 .chat-head{margin-bottom:8px}
 .chat-head b{font-size:13px}
 .chat-head .quote-date{font-size:10px}
 .chat-text{font-size:17px;line-height:1.5}
 .chat-card-foot{font-size:9px;padding-top:7px}
 .quote-inner .section-head{margin-bottom:15px}
 .slide-footnote{font-size:11px;margin-top:12px}
 .first-message-card{padding:16px;margin-bottom:12px;border-radius:18px}
 .first-message-label{font-size:11px}
 .first-message-card .chat-head b{font-size:13px}
 .first-message-card .chat-head span{font-size:10px}
 .first-message-text{font-size:17px;line-height:1.5}
 .first-reply{font-size:14px}
 .first-message-note{font-size:11px}
 .transition-card{padding:14px;border-radius:17px}
 .transition-date{font-size:10px}
 .transition-emoji{font-size:24px;margin:5px 0}
 .transition-card h3{font-size:18px}
 .transition-card blockquote{font-size:15px}
 .transition-card p{font-size:13px}
 .transition-conclusion{padding:14px;gap:9px}
 .transition-conclusion b{font-size:14px}
 .transition-conclusion p{font-size:12px}
 .letter-content{font-size:15px;line-height:1.75;padding:19px 18px;max-height:56svh}
 .secret-hint{font-size:12px}
}



/* Версия 4.0: чуть более компактная типографика, фирменный знак 🤙❤️,
   обновлённый дизайн слайдов с настоящими сообщениями и финальный вопрос. */
.brand-mark{width:48px;min-width:48px;font-size:19px;white-space:nowrap;letter-spacing:-5px;padding-right:4px}
.hero h1{font-size:clamp(38px,5.35vw,70px);line-height:1.07;overflow-wrap:anywhere}
.hero-copy{font-size:15px;line-height:1.72}
.section-head h2{font-size:clamp(27px,3.65vw,44px);line-height:1.12;overflow-wrap:anywhere}
.section-head p{font-size:13px;line-height:1.62}
.chat-text{font-size:clamp(15px,1.4vw,19px);line-height:1.52;overflow-wrap:anywhere;word-break:normal}
.first-message-text{font-size:clamp(16px,1.65vw,20px);line-height:1.5;overflow-wrap:anywhere}
.letter-content{font-size:15px;line-height:1.72;overflow-wrap:anywhere}
.brand-mark{display:flex;align-items:center;justify-content:center;letter-spacing:0!important;white-space:normal;overflow:visible}

/* Слайды 8–17: каждая подборка сообщений — отдельная страница альбома. */
.quote-slide{justify-content:flex-start;padding-top:76px;padding-bottom:94px}
.quote-slide .slide-inner{width:min(1080px,100%);margin:0 auto;padding:20px 24px 18px;border:1px solid rgba(234,197,215,.82);border-radius:30px;background:rgba(255,255,255,.68);box-shadow:0 20px 55px rgba(173,112,145,.13);backdrop-filter:blur(8px)}
.quote-topline{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:0 0 13px}
.quote-chapter-tag,.quote-count{display:inline-flex;align-items:center;gap:7px;padding:8px 12px;border-radius:99px;font-size:10px;font-weight:900;letter-spacing:.07em;color:var(--quote-accent,#bd7898);background:var(--quote-soft,#fff0f6);border:1px solid var(--quote-line,#f0d7e3)}
.quote-count{font-weight:700;letter-spacing:0;color:#9e8292;background:rgba(255,255,255,.8)}
.quote-inner .section-head{text-align:left;max-width:none;margin:0 0 18px}
.quote-inner .section-head .section-kicker{color:var(--quote-accent,#bd7898)}
.quote-inner .section-head h2{font-size:clamp(27px,3.4vw,40px);margin-bottom:7px;color:var(--quote-title,#986681)}
.quote-inner .section-head p{font-size:13px;max-width:760px;color:#987f90}
.quote-slide .chat-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 14px}
.quote-slide .chat-card{position:relative;display:flex;flex-direction:column;justify-content:space-between;min-width:0;min-height:112px;padding:15px 18px 12px;border:1px solid var(--quote-line,#efd5e1);border-radius:22px;background:linear-gradient(145deg,#fff 0%,var(--quote-card,#fff5f8) 100%);box-shadow:0 9px 22px rgba(166,112,140,.09);overflow:hidden;transition:transform .22s ease,box-shadow .22s ease}
.quote-slide .chat-card:hover{transform:translateY(-3px) rotate(-.25deg);box-shadow:0 14px 28px rgba(166,112,140,.15)}
.quote-slide .chat-card:after{content:'🤙❤️';position:absolute;right:13px;top:10px;font-size:15px;opacity:.34;pointer-events:none}
.quote-slide .chat-card.from-honda{border-top-left-radius:8px}
.quote-slide .chat-card.from-svyaz{border-top-right-radius:8px;background:linear-gradient(145deg,#fff 0%,var(--quote-alt,#f8f2ff) 100%)}
.quote-slide .chat-head{display:flex;align-items:center;justify-content:space-between;gap:9px;margin:0 0 9px;padding-right:33px}
.quote-slide .quote-author{display:inline-flex;align-items:center;gap:8px;min-width:0}
.quote-slide .quote-avatar{width:34px;height:34px;flex:0 0 34px;border-radius:12px;background:linear-gradient(145deg,var(--quote-soft,#ffeaf2),var(--quote-alt,#eee8fa));font-size:17px}
.quote-slide .chat-head b{font-size:13px;color:var(--quote-accent,#b96f91)}
.quote-slide .chat-head .quote-date{font-size:10px;color:#a78c9c;white-space:nowrap}
.quote-slide .chat-text{font-family:Georgia,'Times New Roman',serif;font-size:clamp(15px,1.35vw,18px);line-height:1.48;color:#73566a;padding:1px 5px 11px;overflow-wrap:anywhere}
.quote-slide .chat-card-foot{display:flex;justify-content:space-between;align-items:center;gap:8px;border-top:1px dashed var(--quote-line,#e9cbd9);padding-top:7px;color:#b18da0;font-size:8px;letter-spacing:.1em;font-weight:900}
.quote-slide .chat-spark{font-size:14px;opacity:.9}
.quote-bottomline{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:12px;padding:9px 13px;border-radius:15px;background:var(--quote-soft,#fff0f6);color:#a27f92;font-size:10px;font-weight:700}
.quote-bottom-mark{font-size:15px}
/* Десять самостоятельных оттенков и декоративных настроений. */
.quote-theme-1{--quote-accent:#bd7395;--quote-title:#995d7b;--quote-soft:#fff0f6;--quote-alt:#f4eafa;--quote-card:#fff5f8;--quote-line:#f0d5e1;background:radial-gradient(circle at 8% 15%,#f9dce9 0,transparent 30%),linear-gradient(145deg,#fffaf7,#fff1f6 55%,#f7f0fb)}
.quote-theme-2{--quote-accent:#9279ad;--quote-title:#7d638f;--quote-soft:#f1eafb;--quote-alt:#f9edf5;--quote-card:#f7f2fc;--quote-line:#e4d8ef;background:radial-gradient(circle at 92% 10%,#e8def6 0,transparent 31%),linear-gradient(145deg,#fffaf8,#f4effb 56%,#fff2f7)}
.quote-theme-3{--quote-accent:#8c80ad;--quote-title:#75648f;--quote-soft:#efebfa;--quote-alt:#e8f0fa;--quote-card:#f5f2fb;--quote-line:#e0d9ee;background:radial-gradient(circle at 15% 85%,#e5e2f5 0,transparent 32%),linear-gradient(145deg,#faf9ff,#f1effb 60%,#fff3f8)}
.quote-theme-4{--quote-accent:#c18485;--quote-title:#a66b75;--quote-soft:#fff0ed;--quote-alt:#fff6e9;--quote-card:#fff5f0;--quote-line:#f1dcd6;background:radial-gradient(circle at 88% 12%,#ffe8df 0,transparent 30%),linear-gradient(145deg,#fffaf5,#fff0eb 55%,#fff5f8)}
.quote-theme-5{--quote-accent:#8b9b8a;--quote-title:#687f70;--quote-soft:#edf5ee;--quote-alt:#f2effa;--quote-card:#f5faf5;--quote-line:#dceade;background:radial-gradient(circle at 10% 12%,#e0f0e5 0,transparent 30%),linear-gradient(145deg,#fffdf8,#f0f7f1 58%,#f5f0fa)}
.quote-theme-6{--quote-accent:#c17d9f;--quote-title:#a65e83;--quote-soft:#fff0f6;--quote-alt:#fcebf3;--quote-card:#fff6f9;--quote-line:#f0d4e2;background:radial-gradient(circle at 90% 82%,#f8dce9 0,transparent 30%),linear-gradient(145deg,#fffaf8,#fff0f6 57%,#f9f2fb)}
.quote-theme-7{--quote-accent:#c58b72;--quote-title:#a8735e;--quote-soft:#fff2e9;--quote-alt:#f8edf7;--quote-card:#fff7ef;--quote-line:#f0ddce;background:radial-gradient(circle at 12% 18%,#ffe8d9 0,transparent 31%),linear-gradient(145deg,#fffaf5,#fff3e9 55%,#f8f1fb)}
.quote-theme-8{--quote-accent:#9b82b2;--quote-title:#80668f;--quote-soft:#f3ecfa;--quote-alt:#fff0f6;--quote-card:#f8f4fc;--quote-line:#e6d9ef;background:radial-gradient(circle at 85% 12%,#e8def3 0,transparent 30%),linear-gradient(145deg,#fffaf8,#f4effb 60%,#fff1f7)}
.quote-theme-9{--quote-accent:#7f9eae;--quote-title:#648393;--quote-soft:#eaf4f8;--quote-alt:#f5ecf5;--quote-card:#f2f8fb;--quote-line:#d7e6ec;background:radial-gradient(circle at 12% 80%,#deedf3 0,transparent 32%),linear-gradient(145deg,#fffdf9,#eff7fa 58%,#f9f0f7)}
.quote-theme-10{--quote-accent:#bf7891;--quote-title:#9c5e78;--quote-soft:#fff0f5;--quote-alt:#f1eafa;--quote-card:#fff5f8;--quote-line:#efd5e1;background:radial-gradient(circle at 90% 14%,#f6dce7 0,transparent 31%),linear-gradient(145deg,#fffaf8,#fff0f6 58%,#f3effa)}

/* Последний слайд — просим Диану поделиться впечатлением. */
.feedback-slide{background:radial-gradient(circle at 12% 16%,#f8ddea 0,transparent 29%),radial-gradient(circle at 90% 85%,#e9e1f8 0,transparent 31%),linear-gradient(145deg,#fffaf7,#fff0f6 58%,#f5f0fb)}
.feedback-inner{max-width:920px;text-align:center;padding:26px 30px;border:1px solid #efd6e2;border-radius:34px;background:rgba(255,255,255,.76);box-shadow:0 20px 60px rgba(181,113,148,.15);backdrop-filter:blur(9px)}
.feedback-decoration{font-size:42px;margin-bottom:8px;filter:drop-shadow(0 6px 12px rgba(191,120,153,.15))}
.feedback-inner .section-kicker{margin-bottom:12px}
.feedback-inner h2{font-family:Georgia,'Times New Roman',serif;color:#a35f80;font-size:clamp(30px,4.2vw,48px);line-height:1.12;margin:0 auto 12px}
.feedback-lead{max-width:650px;margin:0 auto 24px;color:#9b8191;font-size:15px;line-height:1.65}
.feedback-options{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:13px;max-width:760px;margin:0 auto}
.feedback-option{display:grid;grid-template-columns:46px 1fr;grid-template-rows:auto auto;align-items:center;column-gap:12px;text-align:left;padding:15px 17px;border:1px solid #ecd5e1;border-radius:21px;background:linear-gradient(145deg,#fff,#fff4f8);color:#865e73;box-shadow:0 8px 20px rgba(180,116,147,.08);transition:transform .2s,border-color .2s,box-shadow .2s}
.feedback-option:hover,.feedback-option.selected{transform:translateY(-3px);border-color:#d994b2;box-shadow:0 13px 25px rgba(180,116,147,.15)}
.feedback-option>span{grid-row:1/3;grid-column:1;font-size:27px;text-align:center}
.feedback-option b{font-size:15px;line-height:1.3}
.feedback-option small{font-size:11px;color:#aa8d9d;margin-top:4px}
.feedback-response{max-width:700px;margin:18px auto 0;padding:16px 18px;border:1px solid #e8c9d8;border-radius:19px;background:linear-gradient(135deg,#fff0f6,#f3eefb);color:#925f7c;font-size:15px;line-height:1.6;animation:appear .35s ease both}
.feedback-promise{max-width:700px;margin:22px auto 0;color:#a17f91;font-size:13px;line-height:1.65}
.feedback-promise strong{display:block;color:#a65f82;font-size:15px;margin-top:4px}
.feedback-replay{margin-top:19px}
@media(max-width:760px){
 .quote-slide{padding-top:67px;padding-bottom:90px;justify-content:flex-start}
 .quote-slide .slide-inner{padding:16px 15px 14px;border-radius:23px}
 .quote-topline{align-items:flex-start;flex-wrap:wrap;margin-bottom:10px}
 .quote-chapter-tag,.quote-count{font-size:9px;padding:7px 10px}
 .quote-inner .section-head{margin-bottom:13px}
 .quote-inner .section-head h2{font-size:clamp(25px,6.6vw,34px)}
 .quote-inner .section-head p{font-size:12px;line-height:1.52}
 .quote-slide .chat-grid{grid-template-columns:1fr;gap:9px}
 .quote-slide .chat-card{min-height:0;padding:12px 14px 10px;border-radius:17px}
 .quote-slide .chat-head{margin-bottom:6px}
 .quote-slide .quote-avatar{width:31px;height:31px;flex-basis:31px}
 .quote-slide .chat-text{font-size:15px;line-height:1.42;padding:0 3px 8px}
 .quote-slide .chat-card-foot{font-size:8px;padding-top:6px}
 .quote-bottomline{font-size:9px;margin-top:9px;padding:8px 10px}
 .feedback-inner{padding:22px 16px;border-radius:25px}
 .feedback-inner h2{font-size:clamp(28px,7vw,37px)}
 .feedback-lead{font-size:13px;margin-bottom:17px}
 .feedback-options{grid-template-columns:1fr;gap:9px}
 .feedback-option{padding:12px 14px;grid-template-columns:40px 1fr}
 .feedback-option b{font-size:14px}
 .feedback-promise{font-size:12px;margin-top:17px}
 .feedback-promise strong{font-size:14px}
}
@media(max-height:700px) and (min-width:761px){
 .quote-slide{padding-top:62px;padding-bottom:78px}
 .quote-slide .slide-inner{padding:13px 18px 11px}
 .quote-inner .section-head{margin-bottom:10px}
 .quote-inner .section-head h2{font-size:30px}
 .quote-inner .section-head p{font-size:11px}
 .quote-slide .chat-card{min-height:88px;padding:10px 13px 9px}
 .quote-slide .chat-text{font-size:14px;line-height:1.35;padding-bottom:6px}
 .quote-slide .chat-head{margin-bottom:5px}
 .quote-slide .chat-card-foot{padding-top:5px}
}


/* Версия 5.0 — игра-воспоминание, аккуратные эмодзи и больше нежных деталей. */
button,.btn{max-width:100%;white-space:normal;overflow-wrap:anywhere;line-height:1.35}
.brand-mark{letter-spacing:0!important;padding:0!important;width:48px;min-width:48px;font-size:17px;overflow:visible}
.quote-slide .chat-card:after{font-size:12px;right:10px;top:8px;letter-spacing:0;white-space:nowrap;max-width:none;line-height:1.2}
.quote-slide .chat-head .quote-date{white-space:normal;text-align:right;max-width:46%;line-height:1.25;overflow-wrap:anywhere}
.quote-chapter-tag,.quote-count{white-space:normal;line-height:1.3;max-width:100%;overflow-wrap:anywhere}
.stat-label,.stat-note,.time-card h3,.time-card p,.achievement-card strong,.achievement-card small{overflow-wrap:anywhere;word-break:normal}
.chat-text{overflow-wrap:anywhere;word-break:normal}
.controls{max-width:calc(100vw - 16px)}
.quest-toggle{border:1px solid rgba(240,213,225,.9);background:rgba(255,255,255,.9);backdrop-filter:blur(12px);color:#b16f90;border-radius:15px;min-height:40px;padding:7px 10px;display:flex;align-items:center;gap:5px;font-size:15px;box-shadow:0 5px 20px rgba(178,119,150,.08)}
.quest-toggle b{font-size:11px;white-space:nowrap}
.quest-panel{position:fixed;z-index:250;right:18px;top:68px;width:min(390px,calc(100vw - 24px));max-height:calc(100svh - 90px);overflow:auto;background:rgba(255,251,253,.98);border:1px solid #efd4e1;border-radius:26px;padding:17px;box-shadow:0 24px 60px rgba(150,91,122,.24);display:none;backdrop-filter:blur(18px)}
.quest-panel.open{display:block;animation:appear .24s ease both}
.quest-panel-head{display:flex;justify-content:space-between;align-items:flex-start;gap:12px}
.quest-panel-head span{font-size:9px;font-weight:900;letter-spacing:.13em;color:#c58aa5}
.quest-panel-head h3{margin:5px 0 0;font:700 23px Georgia,serif;color:#a35f80}
.quest-panel-head button{border:0;background:#fff0f5;color:#b87997;border-radius:50%;width:34px;height:34px;font-size:23px;flex:0 0 auto}
.quest-intro{font-size:12px;line-height:1.55;color:#a38797;margin:12px 0}
.quest-progress{height:9px;border-radius:99px;background:#f2e3eb;overflow:hidden}
.quest-progress span{display:block;width:0;height:100%;border-radius:99px;background:linear-gradient(90deg,#e6a1bd,#c3a9df);transition:width .35s ease}
.quest-progress-label{display:flex;justify-content:space-between;align-items:center;font-size:10px;font-weight:800;color:#ad7c96;margin:7px 2px 10px}
.quest-list{display:grid;gap:8px}
.quest-item{width:100%;display:grid;grid-template-columns:37px minmax(0,1fr) 22px;gap:9px;align-items:center;text-align:left;border:1px solid #f0dce5;background:linear-gradient(135deg,#fff,#fff6fa);border-radius:16px;padding:10px;color:#8f687d;transition:.2s}
.quest-item:hover{transform:translateY(-2px);border-color:#e4b4c9}
.quest-item.done{background:linear-gradient(135deg,#f3faf5,#fff7fb);border-color:#cfe4d5}
.quest-icon{width:42px;min-width:42px;height:36px;display:grid;place-items:center;border-radius:12px;background:#fbedf3;font-size:16px;white-space:nowrap;word-break:keep-all;flex-shrink:0;overflow:visible}
.quest-item b{display:block;font-size:12px;color:#986a83;line-height:1.3}
.quest-item small{display:block;font-size:10px;color:#b193a4;margin-top:3px;line-height:1.35}
.quest-item i{font-style:normal;font-size:18px;color:#d09ab3;text-align:center}
.quest-item.done i{color:#7ca98c;font-weight:900}
.quest-reward{margin-top:12px;padding:13px;border-radius:17px;text-align:center;background:linear-gradient(135deg,#fff0f6,#f3eefb);border:1px solid #ecd6e3;color:#9b6b85;animation:appear .3s ease both}
.quest-reward-icon{font-size:28px;margin-bottom:4px}
.quest-reward b{font:700 16px Georgia,serif}
.quest-reward p{font-size:11px;line-height:1.5;margin:6px 0 0}
.gallery-actions{display:flex;align-items:center;justify-content:center;gap:10px;flex-wrap:wrap;margin:0 auto 12px;position:relative}
.favorite-counter{font-size:11px;color:#ad8298;font-weight:800;padding:8px 11px;border-radius:30px;background:rgba(255,255,255,.78);border:1px solid var(--line)}
.hidden-token{border:1px solid rgba(234,190,210,.85);background:rgba(255,248,251,.9);color:#b87596;border-radius:14px;width:42px;height:38px;display:inline-grid;place-items:center;font-size:16px;box-shadow:0 6px 16px rgba(173,112,145,.13);animation:tokenPulse 2.8s ease-in-out infinite;z-index:4}
@keyframes tokenPulse{50%{transform:translateY(-3px) rotate(5deg);box-shadow:0 9px 19px rgba(173,112,145,.22)}}
.hero-token{position:absolute;right:3%;bottom:14%;width:39px;height:36px;font-size:13px}
.gallery-token{width:38px;height:34px}
.night-actions{display:flex;flex-wrap:wrap;gap:9px;align-items:center}
.photo-modal-actions{display:flex;align-items:center;justify-content:center;gap:8px;flex-wrap:wrap;margin-top:12px}
.photo-modal-actions .btn{font-size:11px}
.quote-save{align-self:flex-start;border:1px solid var(--quote-line,#eed5e0);background:var(--quote-soft,#fff1f6);color:var(--quote-accent,#b66f90);border-radius:99px;padding:7px 11px;font-size:10px;font-weight:900;margin-top:9px;transition:.2s}
.quote-save.saved{background:#edf6ef;color:#628c6e;border-color:#cde2d1}
.chat-card{cursor:default}
.chat-card .chat-card-foot{flex-wrap:wrap}.quote-bottomline{flex-wrap:wrap}.quote-slide .quote-avatar{font-size:14px;letter-spacing:0;overflow:visible}
.cute-mini-note{display:inline-flex;align-items:center;gap:7px;padding:8px 12px;border:1px dashed #e9bfd1;border-radius:15px;color:#b27a96;background:rgba(255,255,255,.75);font-size:11px;font-weight:800}
@media(max-width:560px){
 .top-actions{gap:4px}.quest-toggle{min-height:36px;padding:5px 7px;font-size:13px;border-radius:13px}.quest-toggle b{font-size:10px}.top-btn{width:35px;height:35px}.counter{padding:8px 9px}
 .quest-panel{right:8px;top:58px;width:calc(100vw - 16px);padding:14px;max-height:calc(100svh - 72px)}
 .quest-panel-head h3{font-size:20px}.quest-intro{font-size:11px}.quest-item{padding:9px;grid-template-columns:40px minmax(0,1fr) 20px}.quest-icon{width:38px;min-width:38px;height:34px;font-size:15px;white-space:nowrap;word-break:keep-all}.quest-item b{font-size:11px}.quest-item small{font-size:9px}
 .gallery-actions{gap:6px}.gallery-actions .btn{font-size:10px;padding:9px 11px}.favorite-counter{font-size:9px;padding:7px 8px}
 .hero-token{right:0;bottom:6%;width:35px;height:33px;font-size:12px}
 .photo-modal-actions{gap:5px}.photo-modal-actions .btn{padding:8px 10px}
 .quote-slide .chat-head .quote-date{max-width:43%;font-size:9px}
}
@media(max-width:360px){#soundToggle{display:none}.brand small{display:none}.brand{gap:6px}.brand-mark{width:34px;min-width:34px}.counter{font-size:9px}}


/* v6: аккуратные эмодзи и дополнительные игровые детали */
button,.btn{max-width:100%;overflow-wrap:normal;word-break:normal;text-wrap:pretty}
.brand-mark,.quest-toggle,.top-btn,.stat-icon,.quote-avatar,.quote-spark,.quote-bottom-mark,.sticker,.hidden-token,.secret-heart,.feedback-decoration,.feedback-option>span,.transition-emoji,.memory-note-stamp{white-space:nowrap;word-break:keep-all;flex-shrink:0}
.hero h1,.section-head h2,.future h2,.feedback-inner h2{overflow-wrap:anywhere;text-wrap:balance}
.chat-text,.quote-slide .chat-text,.letter-content,.feedback-response,.memory-note blockquote{overflow-wrap:anywhere;word-break:normal}
.feedback-extra-actions{display:flex;justify-content:center;flex-wrap:wrap;gap:9px;margin-top:16px}
.feedback-extra-actions .btn{font-size:11px;padding:10px 14px}
.quote-bottomline{align-items:center;gap:10px}
.quote-bottomline .btn{white-space:normal;line-height:1.25}
.heart-pop{font-size:clamp(12px,2.4vw,17px);max-width:26px;white-space:nowrap;word-break:keep-all;animation:pop 1s ease-out forwards}
@keyframes pop{to{opacity:0;transform:translate(var(--dx),-58px) scale(1.25) rotate(14deg)}}
.memory-modal{position:fixed;inset:0;z-index:650;background:rgba(93,64,83,.38);backdrop-filter:blur(7px);display:none;align-items:center;justify-content:center;padding:18px}
.memory-modal.open{display:flex;animation:appear .2s ease both}
.memory-note{position:relative;width:min(560px,100%);padding:30px 28px 24px;border:1px solid #efd0df;border-radius:28px;background:linear-gradient(145deg,#fffefa,#fff0f6 65%,#f6f0fb);box-shadow:0 24px 70px rgba(123,76,103,.25);text-align:center;overflow:hidden}
.memory-note:before,.memory-note:after{content:'✦';position:absolute;color:#e8b6cc;opacity:.65;font-size:30px}
.memory-note:before{left:16px;top:17px}.memory-note:after{right:18px;bottom:15px}
.memory-note-stamp{font-size:32px;margin-bottom:8px;filter:drop-shadow(0 5px 8px rgba(195,126,160,.2))}
.memory-note-kicker{font-size:9px;font-weight:900;letter-spacing:.13em;color:#bd86a0}
.memory-note-author{display:inline-flex;margin:14px auto 4px;padding:7px 14px;border:1px solid #f0d7e3;border-radius:99px;background:#fff;color:#a86f8c;font-weight:900;font-size:12px}
.memory-note blockquote{margin:12px auto 10px;max-width:450px;color:#865b72;font:22px/1.5 Georgia,serif}
.memory-note-meta{font-size:10px;color:#b292a3}
.memory-note-actions{display:flex;justify-content:center;flex-wrap:wrap;gap:8px;margin-top:18px}
.memory-note-actions .btn{font-size:11px;padding:10px 14px}
.memory-close{position:absolute;right:13px;top:12px;z-index:8;width:34px;height:34px;border:0;border-radius:50%;background:#fff;color:#ad7791;font-size:22px}
@media(max-width:560px){.memory-note{padding:27px 19px 21px;border-radius:22px}.memory-note blockquote{font-size:19px;line-height:1.4}.memory-note-actions{flex-direction:column}.memory-note-actions .btn{width:100%}.feedback-extra-actions{flex-direction:column;align-items:stretch}.feedback-extra-actions .btn{width:100%}}


/* Версия 7: больше интерактивности, игры и мягких деталей */
.slide:before{content:"🎀";position:absolute;right:clamp(12px,4vw,54px);top:clamp(68px,10vh,100px);font-size:clamp(20px,3vw,34px);opacity:.2;transform:rotate(12deg);pointer-events:none;z-index:0;filter:drop-shadow(0 5px 8px rgba(190,130,160,.12))}
.slide-inner{position:relative;z-index:1}
.btn{position:relative;overflow:hidden}
.btn:after{content:"";position:absolute;top:-60%;left:-35%;width:25%;height:220%;background:rgba(255,255,255,.25);transform:rotate(25deg);transition:left .55s ease;pointer-events:none}
.btn:hover:after{left:120%}
.quest-item{min-height:58px}.quest-item.done .quest-icon{background:#e8f4eb}
.flame-game{max-width:780px;margin:17px auto 0;padding:16px 18px;border:1px solid #f0d7e3;border-radius:22px;background:linear-gradient(135deg,#fff9f3,#fff0f6 65%,#f4effb);box-shadow:0 10px 24px rgba(183,112,146,.08)}
.flame-game-top{display:flex;align-items:center;gap:12px}.flame-game-emoji{display:grid;place-items:center;flex:0 0 52px;width:52px;height:52px;border-radius:18px;background:linear-gradient(145deg,#ffe4d5,#fff0f4);font-size:29px;animation:flameBreathe 1.8s ease-in-out infinite}
@keyframes flameBreathe{50%{transform:translateY(-3px) scale(1.05);filter:drop-shadow(0 5px 8px rgba(231,130,80,.22))}}
.flame-game-top b{display:block;color:#9e607e;font:700 17px Georgia,serif}.flame-game-top small{display:block;color:#a78a99;font-size:11px;line-height:1.45;margin-top:4px}
.flame-meter{height:10px;border-radius:99px;background:#f2e3eb;overflow:hidden;margin:13px 0 9px}.flame-meter span{display:block;height:100%;width:0;border-radius:99px;background:linear-gradient(90deg,#f6bd87,#e98c9e,#d59bd0);transition:width .3s ease}
.flame-game-bottom{display:flex;align-items:center;justify-content:space-between;gap:10px;color:#ac7893;font-size:12px;font-weight:900}.flame-message{text-align:center;color:#b38a9e;font-size:11px;margin-top:10px;min-height:16px}
.high-five-count{display:inline-block;white-space:nowrap;font-size:11px;opacity:.8}
.future-actions{display:flex;justify-content:center;flex-wrap:wrap;gap:10px;margin-top:22px}
.capsule-modal{position:fixed;inset:0;z-index:680;background:rgba(78,55,78,.4);backdrop-filter:blur(8px);display:none;align-items:center;justify-content:center;padding:18px}
.capsule-modal.open{display:flex;animation:appear .24s ease both}
.capsule-card{position:relative;width:min(560px,100%);padding:30px 28px 25px;border:1px solid #eed1df;border-radius:30px;background:radial-gradient(circle at 50% 0%,#fff 0%,#fff2f7 55%,#f3edfb 100%);box-shadow:0 28px 80px rgba(110,72,100,.27);text-align:center;overflow:hidden}
.capsule-card:before,.capsule-card:after{content:'✧';position:absolute;color:#e5b3ca;font-size:34px;opacity:.65}.capsule-card:before{left:17px;top:15px}.capsule-card:after{right:18px;bottom:15px}
.capsule-close{position:absolute;right:13px;top:12px;z-index:3;width:35px;height:35px;border:0;border-radius:50%;background:#fff;color:#ad7791;font-size:22px}
.capsule-art{font-size:31px;letter-spacing:4px;margin:0 0 9px;white-space:nowrap}.capsule-kicker{font-size:9px;font-weight:900;letter-spacing:.13em;color:#bd86a0}
.capsule-card h3{margin:12px 0 8px;color:#a45f81;font:700 26px/1.2 Georgia,serif}.capsule-card p{max-width:440px;margin:0 auto;color:#87667a;font:19px/1.55 Georgia,serif;overflow-wrap:anywhere;min-height:84px;display:grid;place-items:center}
.capsule-actions{display:flex;justify-content:center;flex-wrap:wrap;gap:8px;margin-top:20px}
.capsule-actions .btn{font-size:11px;padding:10px 14px}
@media(max-width:560px){.slide:before{top:60px;right:9px;font-size:18px}.flame-game{padding:12px 13px;border-radius:18px;margin-top:11px}.flame-game-emoji{width:43px;height:43px;flex-basis:43px;font-size:24px;border-radius:15px}.flame-game-top b{font-size:14px}.flame-game-top small{font-size:9px}.flame-game-bottom{font-size:10px;flex-wrap:wrap}.flame-game-bottom .btn{font-size:10px;padding:8px 11px}.capsule-card{padding:27px 19px 22px;border-radius:23px}.capsule-card h3{font-size:22px}.capsule-card p{font-size:17px;min-height:95px}.capsule-actions{flex-direction:column}.capsule-actions .btn{width:100%}.future-actions{flex-direction:column;align-items:stretch}.future-actions .btn{width:100%}}
@media(max-width:360px){.flame-game-top small{font-size:8px}.flame-game-bottom .btn{max-width:100%;white-space:normal}.capsule-art{font-size:25px}}



/* Базовые правила 8.0; читаемость и адаптивная раскладка дополнены блоком 8.1 ниже. */
:root{--slide-fit-gap:1px}
.slide{padding:64px 20px 82px}
.section-head{margin-bottom:16px}
.section-head h2{font-size:clamp(25px,3.35vw,39px);line-height:1.1}
.section-head p{font-size:12px;line-height:1.5}
.hero h1{font-size:clamp(36px,5vw,66px);line-height:1.03}
.hero-copy{font-size:14px;line-height:1.62}
.hero-note{font-size:11px;margin-top:12px}
.timeline-row{gap:10px}
.time-card{min-height:0;padding:13px 14px}
.time-card h3{font-size:16px;margin:8px 0 6px}
.time-card p{font-size:11px;line-height:1.42}
.time-tag{margin-top:8px;padding:5px 8px}
.stats-grid{gap:10px}
.stat-card{min-height:112px;padding:14px 15px}
.stat-number{font-size:34px}
.stat-label{font-size:11px;line-height:1.3}
.stat-note{font-size:9px;line-height:1.35}
.stats-foot{font-size:9px;line-height:1.45;margin-top:9px}
.night-scene{padding:20px;gap:18px}
.night-scene h3{font-size:clamp(21px,2.4vw,29px)}
.night-scene p{font-size:11px;line-height:1.5;margin:7px 0}
.night-widget{padding:14px}
.night-widget strong{font-size:27px}
.photo-card img{height:min(32vh,245px)}
.video-thumb{height:min(30vh,220px)}
.flame-game{margin-top:11px;padding:12px 15px}
.flame-game-top b{font-size:15px}
.flame-game-top small{font-size:10px;line-height:1.35}
.flame-meter{margin:9px 0 7px}
.flame-message{margin-top:6px}
.transition-grid{gap:9px}
.transition-card{padding:12px 13px}
.transition-card h3{font-size:16px;margin-bottom:6px}
.transition-card blockquote{font-size:12px;line-height:1.35;padding:8px 9px;margin-bottom:6px}
.transition-card p{font-size:10px;line-height:1.42}
.transition-date{font-size:9px}
.transition-emoji{font-size:22px;margin:5px 0}
.transition-conclusion{margin-top:10px;padding:11px 13px;gap:9px}
.transition-conclusion b{font-size:13px;margin-bottom:3px}
.transition-conclusion p{font-size:10px;line-height:1.4}
.first-message-card{padding:14px 17px;margin-bottom:10px}
.first-message-label{font-size:10px;margin-bottom:7px;padding:5px 9px}
.first-message-text{font-size:16px;line-height:1.4}
.first-reply{font-size:12px;line-height:1.4;padding:8px 10px;margin-top:8px}
.first-message-note{font-size:10px;line-height:1.4;margin-top:6px}
.quote-slide{padding-top:64px;padding-bottom:80px}
.quote-slide .slide-inner{padding:14px 17px 12px;border-radius:24px}
.quote-topline{margin-bottom:8px;gap:8px}
.quote-chapter-tag,.quote-count{font-size:8px;padding:6px 9px}
.quote-inner .section-head{margin-bottom:12px}
.quote-inner .section-head h2{font-size:clamp(24px,3vw,35px);margin-bottom:5px}
.quote-inner .section-head p{font-size:11px;line-height:1.4}
.quote-slide .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.quote-slide .chat-card{min-height:0;padding:9px 10px 8px;border-radius:16px}
.quote-slide .chat-head{gap:5px;margin-bottom:5px;padding-right:25px}
.quote-slide .quote-avatar{width:26px;height:26px;flex-basis:26px;border-radius:9px;font-size:12px}
.quote-slide .chat-head b{font-size:11px}
.quote-slide .chat-head .quote-date{font-size:8px}
.quote-slide .chat-card:after{font-size:10px;right:7px;top:7px}
.quote-slide .chat-text{font-size:12px;line-height:1.32;padding:0 2px 6px}
.quote-slide .chat-card-foot{font-size:7px;padding-top:5px;letter-spacing:.04em}
.quote-slide .chat-spark{font-size:11px}
.quote-save{font-size:8px;padding:5px 8px;margin-top:5px}
.quote-bottomline{margin-top:8px;padding:6px 9px;font-size:8px;gap:6px}
.quote-bottomline .btn{font-size:9px;padding:7px 10px}
.achievement-grid{gap:9px}
.achievement-card{min-height:0;padding:12px}
.achievement-icon{font-size:23px;margin-bottom:5px}
.achievement-card strong{font-size:13px}
.achievement-card small,.achievement-detail{font-size:9px;line-height:1.35}
.game-box{padding:17px}
.game-question{font-size:clamp(18px,2.5vw,25px);margin:9px 0 13px}
.answer{padding:10px 12px;font-size:11px}
.secret-box{padding:19px}
.secret-hint{font-size:11px;line-height:1.45}
.feedback-inner{padding:20px 23px}
.feedback-inner h2{font-size:clamp(27px,3.5vw,41px)}
.feedback-lead{font-size:12px;line-height:1.5;margin-bottom:15px}
.feedback-option{padding:11px 13px;grid-template-columns:38px 1fr;column-gap:9px}
.feedback-option b{font-size:13px}
.feedback-option small{font-size:9px}
.feedback-promise{font-size:11px;line-height:1.45;margin-top:13px}
.feedback-promise strong{font-size:13px}
.feedback-response{font-size:12px;line-height:1.45;margin-top:12px;padding:11px 13px}
.feedback-replay{margin-top:12px}

@media(max-height:820px) and (min-width:561px){
 .slide{padding-top:55px;padding-bottom:68px}
 .section-head{margin-bottom:10px}
 .section-head h2{font-size:clamp(23px,2.7vw,32px)}
 .section-head p{font-size:10px;line-height:1.35}
 .timeline-row{gap:8px}
 .time-card{padding:9px 10px}
 .time-card h3{font-size:14px;margin:5px 0 4px}
 .time-card p{font-size:9px;line-height:1.3}
 .stats-grid{gap:8px}
 .stat-card{min-height:90px;padding:10px}
 .stat-icon{width:28px;height:28px;font-size:15px;margin-bottom:6px}
 .stat-number{font-size:29px}
 .stat-label{font-size:10px;margin-top:5px}
 .stat-note,.stats-foot{font-size:8px}
 .night-scene{padding:13px;gap:12px}
 .night-scene h3{font-size:21px}
 .night-scene p{font-size:9px;line-height:1.35;margin:5px 0}
 .night-widget{padding:10px}
 .night-widget strong{font-size:23px}
 .photo-card img{height:25vh}
 .video-thumb{height:24vh}
 .flame-game{padding:9px 12px;margin-top:7px}
 .flame-game-top b{font-size:13px}
 .flame-game-top small{font-size:9px}
 .flame-meter{margin:6px 0}
 .transition-card{padding:9px 10px}
 .transition-card h3{font-size:14px}
 .transition-card blockquote{font-size:10px;line-height:1.25;padding:6px 8px}
 .transition-card p{font-size:9px;line-height:1.3}
 .transition-conclusion{padding:8px 10px;margin-top:7px}
 .transition-conclusion p{font-size:9px}
 .first-message-card{padding:10px 13px;margin-bottom:7px}
 .first-message-text{font-size:13px}
 .first-reply{font-size:10px;padding:6px 8px}
 .quote-slide{padding-top:55px;padding-bottom:68px}
 .quote-slide .slide-inner{padding:10px 13px 8px}
 .quote-inner .section-head{margin-bottom:8px}
 .quote-inner .section-head h2{font-size:27px}
 .quote-inner .section-head p{font-size:9px}
 .quote-slide .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
 .quote-slide .chat-card{padding:7px 8px 6px}
 .quote-slide .chat-text{font-size:10px;line-height:1.25;padding-bottom:4px}
 .quote-slide .chat-head{margin-bottom:3px}
 .quote-slide .quote-avatar{width:22px;height:22px;flex-basis:22px;font-size:10px}
 .quote-slide .chat-head b{font-size:9px}
 .quote-slide .chat-head .quote-date{font-size:7px}
 .quote-slide .chat-card-foot{font-size:6px;padding-top:4px}
 .quote-save{font-size:7px;padding:4px 6px;margin-top:3px}
 .quote-bottomline{margin-top:5px;padding:5px 7px;font-size:7px}
 .quote-bottomline .btn{font-size:8px;padding:5px 8px}
 .feedback-inner{padding:13px 18px}
 .feedback-inner h2{font-size:30px}
 .feedback-lead{font-size:10px;margin-bottom:8px}
 .feedback-options{gap:7px}
 .feedback-option{padding:8px 10px}
 .feedback-promise{margin-top:8px;font-size:9px}
 .feedback-response{margin-top:8px;padding:7px 10px;font-size:10px}
 .feedback-replay{margin-top:7px}
}

@media(max-width:850px){
 .timeline-row{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
 .transition-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
 .transition-card{padding:10px}
 .quote-slide .chat-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:560px){
 .slide{padding:55px 11px 72px;justify-content:flex-start}
 .slide-inner{width:100%}
 .section-head{margin-bottom:10px}
 .section-head h2{font-size:clamp(22px,6.2vw,29px);line-height:1.08;margin-bottom:6px}
 .section-head p{font-size:10px;line-height:1.38}
 .section-kicker{font-size:9px;margin-bottom:5px}
 .hero h1{font-size:clamp(30px,8.5vw,38px);line-height:1.02;margin:9px 0 7px}
 .hero-sub{font-size:17px;margin-bottom:5px}
 .hero-copy{font-size:11px;line-height:1.38;margin-bottom:8px}
 .hero-note{font-size:9px;line-height:1.35;margin-top:7px}
 .eyebrow{font-size:9px;padding:6px 9px}
 .hero-grid{gap:0}
 .hero-photos{height:19svh;min-height:125px;max-height:160px}
 .hero-blob{width:145px;height:145px}
 .polaroid{width:86px;padding:5px 5px 21px}
 .polaroid img{height:89px}
 .polaroid span{font-size:8px;bottom:5px}
 .polaroid.two{width:82px}
 .polaroid.two img{height:82px}
 .polaroid.three{width:86px}
 .polaroid.three img{height:88px}
 .sticker{font-size:22px}
 .btn{padding:10px 15px;font-size:11px}
 .btn.small{padding:7px 10px;font-size:9px}
 .timeline-row{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}
 .time-card{padding:8px;border-radius:12px}
 .time-date{font-size:8px;letter-spacing:0}
 .time-card h3{font-size:11px;line-height:1.12;margin:4px 0}
 .time-card p{font-size:8px;line-height:1.22}
 .time-tag{display:none}
 .slide-footnote{font-size:8px;line-height:1.3;margin-top:7px}
 .stats-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}
 .stat-card{min-height:77px;padding:8px;border-radius:13px}
 .stat-icon{width:23px;height:23px;border-radius:8px;font-size:12px;margin-bottom:4px}
 .stat-number{font-size:24px}
 .stat-label{font-size:9px;line-height:1.18;margin-top:4px}
 .stat-note{font-size:7px;line-height:1.2;margin-top:3px}
 .stats-foot{font-size:7px;line-height:1.25;margin-top:6px}
 .night-scene{grid-template-columns:1fr;padding:10px;border-radius:17px;gap:8px}
 .night-scene h3{font-size:18px;line-height:1.15;margin:0 0 5px}
 .night-scene p{font-size:9px;line-height:1.28;margin:4px 0}
 .night-actions{gap:5px}
 .night-actions .btn{padding:6px 8px;font-size:8px}
 .night-widget{padding:8px;border-radius:14px}
 .moon{font-size:28px}
 .stars{font-size:12px;letter-spacing:8px;margin:1px 0 4px}
 .night-widget strong{font-size:20px}
 .night-widget small{font-size:8px;margin:3px 0 7px}
 .cute-mini-note{font-size:8px;padding:5px 8px}
 .gallery-actions{gap:5px;margin-bottom:6px}
 .gallery-actions .btn{font-size:8px;padding:6px 8px}
 .favorite-counter{font-size:8px;padding:5px 7px}
 .gallery-token{width:30px;height:28px;font-size:12px}
 .carousel-track{gap:8px;padding:6px 2px 9px}
 .photo-card,.video-card{flex-basis:68%;max-width:68%}
 .photo-card{padding:5px 5px 24px}
 .photo-card img{height:22svh;max-height:145px}
 .photo-card span{font-size:8px;bottom:6px}
 .video-thumb{height:20svh;max-height:135px}
 .video-info{padding:7px 8px}
 .video-info strong{font-size:11px}
 .video-info span{font-size:8px;line-height:1.25;margin-top:3px}
 .play{width:34px;height:34px;font-size:13px}
 .carousel-controls button{width:30px;height:30px;font-size:16px}
 .flame-game{padding:8px 9px;margin-top:6px;border-radius:14px}
 .flame-game-top{gap:7px}
 .flame-game-emoji{width:32px;height:32px;flex-basis:32px;font-size:18px;border-radius:10px}
 .flame-game-top b{font-size:11px}
 .flame-game-top small{font-size:8px;line-height:1.25}
 .flame-meter{height:7px;margin:5px 0}
 .flame-game-bottom{font-size:8px;gap:5px}
 .flame-game-bottom .btn{font-size:8px;padding:6px 7px}
 .flame-message{font-size:8px;margin-top:4px;min-height:10px}
 .transition-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}
 .transition-card{padding:8px;border-radius:12px}
 .transition-date{font-size:7px}
 .transition-emoji{font-size:16px;margin:3px 0}
 .transition-card h3{font-size:11px;line-height:1.15;margin-bottom:4px}
 .transition-card blockquote{font-size:9px;line-height:1.22;padding:5px 6px;margin-bottom:4px}
 .transition-card p{font-size:8px;line-height:1.25}
 .transition-conclusion{padding:7px 8px;margin-top:6px;gap:6px;border-radius:12px}
 .transition-sign{font-size:18px}
 .transition-conclusion b{font-size:10px;margin-bottom:2px}
 .transition-conclusion p{font-size:8px;line-height:1.25}
 .first-message-card{padding:9px 10px;margin-bottom:6px;border-radius:13px}
 .first-message-label{font-size:8px;padding:4px 7px;margin-bottom:5px}
 .first-message-card .chat-head{margin-bottom:4px}
 .first-message-card .chat-head b{font-size:9px}
 .first-message-card .chat-head span{font-size:8px}
 .first-message-text{font-size:11px;line-height:1.3}
 .first-reply{padding:6px 7px;font-size:9px;line-height:1.25;margin-top:5px}
 .first-message-note{font-size:8px;line-height:1.25;margin-top:4px}
 .quote-slide{padding:55px 9px 72px}
 .quote-slide .slide-inner{padding:9px 9px 8px;border-radius:17px}
 .quote-topline{gap:4px;margin-bottom:5px}
 .quote-chapter-tag,.quote-count{font-size:7px;padding:4px 6px;letter-spacing:0}
 .quote-inner .section-head{margin-bottom:7px}
 .quote-inner .section-head h2{font-size:clamp(20px,5.7vw,26px);margin-bottom:4px}
 .quote-inner .section-head p{font-size:8px;line-height:1.25}
 .quote-slide .chat-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}
 .quote-slide .chat-card{padding:6px 6px 5px;border-radius:11px}
 .quote-slide .chat-head{gap:3px;margin-bottom:3px;padding-right:17px}
 .quote-slide .quote-avatar{width:19px;height:19px;flex-basis:19px;border-radius:6px;font-size:9px}
 .quote-slide .chat-head b{font-size:8px}
 .quote-slide .chat-head .quote-date{font-size:6px;max-width:45%;line-height:1.1}
 .quote-slide .chat-card:after{font-size:8px;right:5px;top:5px}
 .quote-slide .chat-text{font-size:9px;line-height:1.22;padding:0 1px 3px}
 .quote-slide .chat-card-foot{font-size:6px;padding-top:3px;letter-spacing:0}
 .quote-slide .chat-spark{font-size:8px}
 .quote-save{font-size:7px;padding:4px 5px;margin-top:3px;border-radius:8px}
 .quote-bottomline{margin-top:5px;padding:5px 6px;font-size:7px;line-height:1.15;gap:4px;border-radius:9px}
 .quote-bottomline .btn{font-size:7px;padding:5px 6px}
 .achievement-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}
 .achievement-card{padding:8px;min-height:0;border-radius:12px}
 .achievement-icon{font-size:18px;margin-bottom:2px}
 .achievement-card strong{font-size:10px;line-height:1.15}
 .achievement-card small,.achievement-detail{font-size:7px;line-height:1.2}
 .game-box{padding:11px;border-radius:15px}
 .game-step{font-size:8px}
 .game-question{font-size:17px;line-height:1.2;margin:7px 0 9px}
 .answers{gap:5px}
 .answer{padding:7px 8px;font-size:9px;border-radius:10px}
 .game-feedback{font-size:9px;margin-top:6px;min-height:16px}
 .game-dots{margin-top:5px}
 .secret-box{padding:12px;border-radius:15px}
 .secret-heart{width:48px;height:48px;font-size:20px}
 .secret-hint{font-size:9px;line-height:1.35}
 .letter-area .section-head{margin-bottom:7px}
 .envelope{height:145px;max-width:250px;margin:0 auto 7px}
 .envelope-heart{font-size:31px}
 .letter-content{max-height:58svh;padding:12px;font-size:10px;line-height:1.45}
 .future .infinity{font-size:52px}
 .future h2{font-size:clamp(24px,7vw,34px);line-height:1.08;margin:6px 0}
 .future p{font-size:10px;line-height:1.4}
 .future-actions{gap:6px;margin-top:10px}
 .future-actions .btn{font-size:9px;padding:7px 10px}
 .feedback-inner{padding:12px 10px;border-radius:17px}
 .feedback-decoration{font-size:28px;margin-bottom:3px}
 .feedback-inner .section-kicker{font-size:8px;margin-bottom:5px}
 .feedback-inner h2{font-size:clamp(22px,6vw,29px);margin-bottom:6px}
 .feedback-lead{font-size:9px;line-height:1.3;margin-bottom:8px}
 .feedback-options{grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}
 .feedback-option{padding:7px 6px;grid-template-columns:23px 1fr;column-gap:5px;border-radius:11px}
 .feedback-option>span{font-size:17px}
 .feedback-option b{font-size:8px;line-height:1.15}
 .feedback-option small{font-size:7px;line-height:1.15}
 .feedback-promise{font-size:8px;line-height:1.25;margin-top:7px}
 .feedback-promise strong{font-size:9px;margin-top:2px}
 .feedback-response{font-size:9px;line-height:1.3;margin-top:6px;padding:7px 8px;border-radius:11px}
 .feedback-extra-actions{gap:5px;margin-top:7px}
 .feedback-extra-actions .btn{font-size:7px;padding:5px 6px}
 .feedback-replay{margin-top:7px}
 .controls{bottom:6px;padding:4px;gap:4px}
 .control-btn{width:32px;height:31px}
 .control-btn.primary{padding:0 9px}
}
@media(max-width:360px){
 .slide{padding:51px 8px 66px}
 .hero h1{font-size:29px}
 .hero-copy{font-size:10px}
 .hero-photos{height:17svh;min-height:115px}
 .polaroid{width:78px}
 .polaroid img{height:80px}
 .polaroid.two{width:75px}
 .polaroid.two img{height:74px}
 .polaroid.three{width:78px}
 .polaroid.three img{height:78px}
 .quote-slide{padding:51px 7px 66px}
 .quote-slide .slide-inner{padding:7px 7px 6px}
 .quote-slide .chat-grid{gap:4px}
 .quote-slide .chat-text{font-size:8px;line-height:1.18}
 .quote-slide .quote-avatar{width:17px;height:17px;flex-basis:17px}
 .transition-grid{gap:4px}
 .transition-card{padding:6px}
 .transition-card p{font-size:7px}
 .time-card{padding:6px}
 .time-card p{font-size:7px}
 .stat-card{padding:6px;min-height:70px}
 .stat-label{font-size:8px}
 .stat-note{font-size:6px}
 .feedback-option{grid-template-columns:20px 1fr;padding:6px 5px}
 .feedback-option>span{font-size:15px}
}


/* Дополнительная подгонка переходной главы для компактных экранов 320–360 px. */
@media(max-width:360px){
 #slide-transition{padding-top:46px;padding-bottom:60px}
 #slide-transition .section-head{margin-bottom:6px}
 #slide-transition .section-head h2{font-size:21px}
 #slide-transition .section-head p{font-size:7px;line-height:1.2}
 #slide-transition .first-message-card{padding:6px 7px;margin-bottom:4px}
 #slide-transition .first-message-label{font-size:7px;padding:3px 5px;margin-bottom:3px}
 #slide-transition .first-message-text{font-size:9px;line-height:1.18}
 #slide-transition .first-reply{font-size:7px;line-height:1.18;padding:4px 5px;margin-top:3px}
 #slide-transition .first-message-note{font-size:6px;line-height:1.15;margin-top:3px}
 #slide-transition .transition-grid{gap:3px}
 #slide-transition .transition-card{padding:5px}
 #slide-transition .transition-card h3{font-size:9px;line-height:1.1;margin-bottom:3px}
 #slide-transition .transition-card blockquote{font-size:7px;line-height:1.12;padding:3px 4px;margin-bottom:3px}
 #slide-transition .transition-card p{font-size:6px;line-height:1.15}
 #slide-transition .transition-emoji{font-size:13px;margin:2px 0}
 #slide-transition .transition-date{font-size:6px}
 #slide-transition .transition-conclusion{padding:5px 6px;margin-top:4px;gap:4px}
 #slide-transition .transition-conclusion b{font-size:8px}
 #slide-transition .transition-conclusion p{font-size:6px;line-height:1.15}
}


/* Письмо открывается внутри собственного прокручиваемого листа, не растягивая слайд. */
.letter-content{max-height:42svh}
@media(max-width:560px){.letter-content{max-height:40svh}}
@media(max-width:360px){.letter-content{max-height:38svh}}


@media(max-height:820px) and (min-width:561px){.letter-content{max-height:26svh}}



/* Версия 8.1 — единый экранный макет и комфортная типографика.
   При нехватке места уплотняем сетку и отступы, а не уменьшаем основной текст до нечитаемого размера. */
.slide{
  padding:clamp(54px,7.2vh,86px) clamp(14px,2.6vw,38px) clamp(70px,8.5vh,98px);
  justify-content:center;
}
.slide-inner{width:min(1280px,100%);margin:auto}
.section-head{max-width:920px;margin:0 auto clamp(15px,2.1vh,23px)}
.section-kicker{font-size:clamp(10px,.82vw,12px);letter-spacing:.12em;margin-bottom:8px}
.section-head h2{font-size:clamp(29px,3.15vw,45px);line-height:1.13;margin-bottom:9px}
.section-head p{font-size:clamp(13px,1.08vw,16px);line-height:1.56}
.slide-footnote{font-size:12px;line-height:1.5;margin-top:12px}
.eyebrow{font-size:12px;padding:8px 13px}
.hero h1{font-size:clamp(42px,5.2vw,72px);line-height:1.05}
.hero-sub{font-size:clamp(21px,1.9vw,27px)}
.hero-copy{font-size:16px;line-height:1.68}
.hero-note{font-size:13px;line-height:1.5}
.hero-photos{height:min(53vh,470px)}
.time-card{min-height:0;padding:16px 16px 15px}
.time-date{font-size:11px}
.time-card h3{font-size:19px;line-height:1.22}
.time-card p{font-size:13px;line-height:1.5}
.time-tag{font-size:10px}
.stat-card{min-height:120px;padding:15px 16px}
.stat-number{font-size:38px}
.stat-label{font-size:13px;line-height:1.32}
.stat-note{font-size:10.5px;line-height:1.4}
.stats-foot{font-size:10.5px;line-height:1.48}
.night-scene{padding:24px;gap:22px}
.night-scene h3{font-size:clamp(24px,2.7vw,34px)}
.night-scene p{font-size:14px;line-height:1.58}
.night-widget{padding:17px}
.night-widget small{font-size:11px}
.photo-card img{height:min(37vh,330px)}
.video-thumb{height:min(35vh,300px)}
.video-info strong{font-size:16px}
.video-info span{font-size:11px}
.carousel-controls button{width:38px;height:38px}
.flame-game{padding:14px 17px;margin-top:13px}
.flame-game-top b{font-size:17px}
.flame-game-top small{font-size:12px;line-height:1.45}
.flame-game-bottom{font-size:12px}
.flame-game-bottom .btn{font-size:11px}
.flame-message{font-size:11px}
.transition-inner{max-width:1180px}
.first-message-card{padding:16px 20px;margin-bottom:12px}
.first-message-label{font-size:11px;margin-bottom:8px}
.first-message-card .chat-head b{font-size:14px}
.first-message-card .chat-head span{font-size:11px}
.first-message-text{font-size:clamp(16px,1.45vw,20px);line-height:1.45}
.first-reply{font-size:13px;line-height:1.45;padding:9px 12px;margin-top:9px}
.first-message-note{font-size:11px;line-height:1.4;margin-top:7px}
.transition-grid{gap:11px}
.transition-card{padding:13px 14px}
.transition-date{font-size:10px}
.transition-emoji{font-size:23px;margin:5px 0}
.transition-card h3{font-size:17px;line-height:1.2;margin-bottom:6px}
.transition-card blockquote{font-size:13px;line-height:1.4;padding:8px 10px;margin-bottom:7px}
.transition-card p{font-size:11.5px;line-height:1.42}
.transition-conclusion{margin-top:11px;padding:12px 15px;gap:10px}
.transition-conclusion b{font-size:13px;margin-bottom:3px}
.transition-conclusion p{font-size:11.5px;line-height:1.45}
.quote-slide{justify-content:center;padding-top:68px;padding-bottom:88px}
.quote-slide .slide-inner{width:min(1280px,100%);padding:19px 22px 17px;border-radius:28px}
.quote-topline{margin-bottom:10px;gap:10px}
.quote-chapter-tag,.quote-count{font-size:10px;padding:7px 11px}
.quote-inner .section-head{margin-bottom:15px}
.quote-inner .section-head h2{font-size:clamp(29px,3vw,42px);line-height:1.1;margin-bottom:6px}
.quote-inner .section-head p{font-size:14px;line-height:1.48;max-width:850px}
.quote-slide .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:11px 12px}
.quote-slide .chat-card{min-height:132px;padding:13px 14px 11px;border-radius:19px}
.quote-slide .chat-head{gap:7px;margin-bottom:7px;padding-right:30px}
.quote-slide .quote-avatar{width:31px;height:31px;flex-basis:31px;border-radius:10px;font-size:15px}
.quote-slide .chat-head b{font-size:12.5px}
.quote-slide .chat-head .quote-date{font-size:9.5px;white-space:normal;text-align:right;line-height:1.2;max-width:48%}
.quote-slide .chat-card:after{font-size:11px;right:9px;top:8px}
.quote-slide .chat-text{font-size:clamp(14px,1.18vw,16px);line-height:1.4;padding:0 3px 7px}
.quote-slide .chat-card-foot{font-size:8.5px;padding-top:6px;letter-spacing:.06em}
.quote-slide .chat-spark{font-size:12px}
.quote-save{font-size:9px;padding:6px 9px;margin-top:6px}
.quote-bottomline{margin-top:10px;padding:8px 11px;font-size:9.5px;gap:8px}
.quote-bottomline .btn{font-size:10px;padding:8px 11px}
.achievement-grid{gap:11px}
.achievement-card{min-height:0;padding:14px}
.achievement-icon{font-size:27px;margin-bottom:6px}
.achievement-card strong{font-size:14px}
.achievement-card small,.achievement-detail{font-size:10.5px;line-height:1.4}
.game-box{padding:20px}
.game-step{font-size:10px}
.game-question{font-size:clamp(22px,2.5vw,30px);line-height:1.22;margin:11px 0 15px}
.answer{padding:11px 13px;font-size:13px}
.game-feedback{font-size:12px}
.secret-box{padding:22px}
.secret-heart{width:76px;height:76px;font-size:30px}
.secret-hint{font-size:13px;line-height:1.52}
.secret-result{font-size:17px}
.letter-area .section-head{margin-bottom:12px}
.envelope{height:min(25vh,220px);margin:14px auto 12px}
.letter-content{max-height:38svh;padding:16px 19px;font-size:14px;line-height:1.62}
.future h2{font-size:clamp(32px,3.6vw,48px);line-height:1.12}
.future p{font-size:15px;line-height:1.6}
.future .infinity{font-size:clamp(58px,6vw,86px)}
.future-actions{gap:10px;margin-top:16px}
.future-actions .btn{font-size:12px;padding:11px 16px}
.feedback-inner{max-width:980px;padding:24px 28px}
.feedback-decoration{font-size:38px}
.feedback-inner h2{font-size:clamp(31px,3.7vw,47px)}
.feedback-lead{font-size:14px;line-height:1.55;margin-bottom:18px}
.feedback-option{padding:13px 15px;grid-template-columns:42px 1fr;column-gap:10px}
.feedback-option>span{font-size:25px}
.feedback-option b{font-size:14px}
.feedback-option small{font-size:10.5px}
.feedback-promise{font-size:12px;line-height:1.5;margin-top:15px}
.feedback-promise strong{font-size:14px}
.feedback-response{font-size:14px;padding:12px 15px}
.feedback-extra-actions .btn,.feedback-replay{font-size:11px}

@media(max-width:1100px) and (min-width:851px){
 .slide-inner{width:min(1120px,100%)}
 .section-head h2{font-size:clamp(28px,3.1vw,38px)}
 .quote-slide .chat-grid{gap:9px}
 .quote-slide .chat-card{padding:11px 12px 10px}
 .quote-slide .chat-text{font-size:14px}
}
@media(max-width:850px) and (min-width:561px){
 .slide{padding:62px 18px 78px}
 .slide-inner{width:min(900px,100%)}
 .section-head{margin-bottom:15px}
 .section-head h2{font-size:clamp(28px,4.2vw,38px)}
 .section-head p{font-size:14px;line-height:1.5}
 .timeline-row{grid-template-columns:repeat(2,minmax(0,1fr));gap:9px}
 .time-card{padding:13px;}
 .time-card h3{font-size:17px}
 .time-card p{font-size:12px}
 .stats-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:9px}
 .stat-card{min-height:98px;padding:11px}
 .stat-number{font-size:31px}
 .stat-label{font-size:12px}
 .stat-note{font-size:10px}
 .night-scene{padding:16px;gap:14px}
 .night-scene p{font-size:12.5px}
 .night-widget{padding:12px}
 .photo-card img{height:31vh}
 .video-thumb{height:29vh}
 .transition-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
 .transition-card{padding:11px}
 .transition-card h3{font-size:15px}
 .transition-card blockquote{font-size:12px}
 .transition-card p{font-size:10.5px}
 .quote-slide{padding:58px 14px 74px}
 .quote-slide .slide-inner{padding:14px 14px 12px}
 .quote-slide .chat-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
 .quote-slide .chat-card{min-height:118px;padding:10px 11px 9px}
 .quote-slide .chat-text{font-size:13px;line-height:1.36}
 .quote-slide .chat-head b{font-size:11.5px}
 .quote-slide .chat-head .quote-date{font-size:8.5px}
 .quote-save{font-size:8.5px}
 .quote-bottomline{font-size:9px}
 .achievement-card{padding:11px}
 .achievement-card strong{font-size:12px}
 .achievement-card small,.achievement-detail{font-size:9.5px}
 .feedback-inner{padding:18px}
}
@media(max-width:560px){
 .slide{padding:53px 10px 69px;justify-content:flex-start}
 .slide-inner{width:100%;max-width:520px}
 .section-head{margin-bottom:11px}
 .section-kicker{font-size:9.5px;letter-spacing:.09em;margin-bottom:5px}
 .section-head h2{font-size:clamp(23px,6.2vw,30px);line-height:1.1;margin-bottom:6px}
 .section-head p{font-size:12px;line-height:1.42}
 .slide-footnote{font-size:9.5px;line-height:1.35;margin-top:8px}
 .hero h1{font-size:clamp(32px,8.4vw,42px);line-height:1.04;margin:10px 0 8px}
 .hero-sub{font-size:19px;margin-bottom:6px}
 .hero-copy{font-size:13px;line-height:1.48;margin-bottom:8px}
 .hero-note{font-size:10.5px;line-height:1.35;margin-top:6px}
 .eyebrow{font-size:10px;padding:6px 9px}
 .hero-grid{gap:0}
 .hero-photos{height:19svh;min-height:130px;max-height:165px}
 .hero-blob{width:150px;height:150px}
 .polaroid{width:88px;padding:5px 5px 22px}
 .polaroid img{height:91px}
 .polaroid span{font-size:8.5px;bottom:5px}
 .polaroid.two{width:82px}.polaroid.two img{height:83px}
 .polaroid.three{width:86px}.polaroid.three img{height:86px}
 .sticker{font-size:22px}
 .btn{padding:9px 13px;font-size:11px}
 .btn.small{padding:7px 9px;font-size:9.5px}
 .timeline-row{grid-template-columns:repeat(2,minmax(0,1fr));gap:7px}
 .time-card{padding:9px;border-radius:13px}
 .time-date{font-size:9px;letter-spacing:0}
 .time-card h3{font-size:12.5px;line-height:1.16;margin:5px 0}
 .time-card p{font-size:10.5px;line-height:1.3}
 .time-tag{display:none}
 .stats-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:7px}
 .stat-card{min-height:88px;padding:8px;border-radius:14px}
 .stat-icon{width:25px;height:25px;font-size:14px;margin-bottom:4px}
 .stat-number{font-size:27px}
 .stat-label{font-size:10px;line-height:1.2;margin-top:4px}
 .stat-note{font-size:9px;line-height:1.2;margin-top:3px}
 .stats-foot{font-size:8.8px;line-height:1.28;margin-top:6px}
 .night-scene{grid-template-columns:1fr;padding:11px;border-radius:17px;gap:8px}
 .night-scene h3{font-size:20px;line-height:1.15;margin:0 0 5px}
 .night-scene p{font-size:11.5px;line-height:1.38;margin:4px 0}
 .night-actions{gap:5px}
 .night-actions .btn{padding:7px 8px;font-size:9.5px}
 .night-widget{padding:9px;border-radius:14px}
 .moon{font-size:31px}
 .stars{font-size:12px;letter-spacing:8px;margin:1px 0 4px}
 .night-widget strong{font-size:21px}
 .night-widget small{font-size:9.5px;margin:3px 0 7px}
 .cute-mini-note{font-size:9px;padding:5px 8px}
 .gallery-actions{gap:6px;margin-bottom:6px}
 .gallery-actions .btn{font-size:9px;padding:7px 8px}
 .favorite-counter{font-size:8.8px;padding:6px 7px}
 .gallery-token{width:30px;height:28px;font-size:12px}
 .carousel-track{gap:8px;padding:7px 2px 10px}
 .photo-card,.video-card{flex-basis:72%;max-width:72%}
 .photo-card{padding:6px 6px 26px}
 .photo-card img{height:25svh;max-height:185px}
 .photo-card span{font-size:9px;bottom:6px}
 .video-thumb{height:24svh;max-height:180px}
 .video-info{padding:8px 9px}
 .video-info strong{font-size:12px}
 .video-info span{font-size:9px;line-height:1.3}
 .play{width:36px;height:36px;font-size:14px}
 .carousel-controls button{width:30px;height:30px;font-size:16px}
 .flame-game{padding:9px 10px;margin-top:8px;border-radius:14px}
 .flame-game-top{gap:7px}
 .flame-game-emoji{width:35px;height:35px;flex-basis:35px;font-size:20px;border-radius:11px}
 .flame-game-top b{font-size:12px}
 .flame-game-top small{font-size:9.5px;line-height:1.28}
 .flame-meter{height:8px;margin:6px 0}
 .flame-game-bottom{font-size:9.5px;gap:5px;flex-wrap:wrap}
 .flame-game-bottom .btn{font-size:9px;padding:7px 8px}
 .flame-message{font-size:9px;margin-top:4px;min-height:12px}
 .transition-inner{max-width:520px}
 .first-message-card{padding:9px 10px;margin-bottom:7px;border-radius:14px}
 .first-message-label{font-size:9px;padding:5px 7px;margin-bottom:5px}
 .first-message-card .chat-head{margin-bottom:5px}
 .first-message-card .chat-head b{font-size:10px}
 .first-message-card .chat-head span{font-size:8.5px}
 .first-message-text{font-size:12px;line-height:1.32}
 .first-reply{font-size:10.5px;line-height:1.28;padding:6px 8px;margin-top:5px}
 .first-message-note{font-size:9px;line-height:1.25;margin-top:4px}
 .transition-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}
 .transition-card{padding:8px;border-radius:12px}
 .transition-date{font-size:8px;letter-spacing:0}
 .transition-emoji{font-size:17px;margin:3px 0}
 .transition-card h3{font-size:11.5px;line-height:1.15;margin-bottom:4px}
 .transition-card blockquote{font-size:10.5px;line-height:1.25;padding:5px 6px;margin-bottom:4px}
 .transition-card p{font-size:9px;line-height:1.24}
 .transition-conclusion{padding:7px 8px;margin-top:6px;gap:6px;border-radius:12px}
 .transition-sign{font-size:19px}
 .transition-conclusion b{font-size:10px;line-height:1.2;margin-bottom:2px}
 .transition-conclusion p{font-size:9px;line-height:1.25}
 .quote-slide{padding:48px 7px 64px;justify-content:flex-start}
 .quote-slide .slide-inner{padding:10px 9px 9px;border-radius:17px}
 .quote-topline{gap:4px;margin-bottom:6px;align-items:center}
 .quote-chapter-tag,.quote-count{font-size:7.5px;padding:5px 6px;letter-spacing:0}
 .quote-inner .section-head{margin-bottom:8px}
 .quote-inner .section-head h2{font-size:clamp(22px,6vw,27px);line-height:1.08;margin-bottom:4px}
 .quote-inner .section-head p{font-size:10.5px;line-height:1.3}
 .quote-slide .chat-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}
 .quote-slide .chat-card{min-height:0;padding:7px 7px 6px;border-radius:12px}
 .quote-slide .chat-head{gap:3px;margin-bottom:4px;padding-right:18px;align-items:flex-start}
 .quote-slide .quote-avatar{width:20px;height:20px;flex-basis:20px;border-radius:7px;font-size:9px}
 .quote-slide .chat-head b{font-size:8.8px;line-height:1.2}
 .quote-slide .chat-head .quote-date{font-size:7px;max-width:46%;line-height:1.12}
 .quote-slide .chat-card:after{font-size:8px;right:5px;top:5px}
 .quote-slide .chat-text{font-size:10.5px;line-height:1.28;padding:0 1px 4px}
 .quote-slide .chat-card-foot{font-size:6.8px;padding-top:4px;letter-spacing:0}
 .quote-slide .chat-spark{font-size:8px}
 .quote-save{font-size:7.5px;padding:4px 5px;margin-top:3px;border-radius:8px}
 .quote-bottomline{margin-top:6px;padding:5px 6px;font-size:7.5px;line-height:1.2;gap:4px;border-radius:10px;flex-wrap:wrap}
 .quote-bottomline .btn{font-size:8px;padding:6px 7px}
 .achievement-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:7px}
 .achievement-card{padding:9px;min-height:0;border-radius:13px}
 .achievement-icon{font-size:20px;margin-bottom:3px}
 .achievement-card strong{font-size:11px;line-height:1.2}
 .achievement-card small,.achievement-detail{font-size:9px;line-height:1.24}
 .game-box{padding:12px;border-radius:16px}
 .game-step{font-size:9px}
 .game-question{font-size:18px;line-height:1.2;margin:7px 0 9px}
 .answers{grid-template-columns:1fr;gap:6px}
 .answer{padding:8px 9px;font-size:10.5px;border-radius:11px}
 .game-feedback{font-size:10px;margin-top:6px;min-height:15px}
 .game-dots{margin-top:5px}
 .secret-box{padding:13px;border-radius:16px}
 .secret-hearts{gap:10px;margin:9px 0}
 .secret-heart{width:54px;height:54px;font-size:23px;border-radius:14px}
 .secret-result{font-size:14px;min-height:20px}
 .secret-hint{font-size:10.5px;line-height:1.32}
 .letter-area .section-head{margin-bottom:7px}
 .envelope{height:150px;max-width:255px;margin:5px auto 7px}
 .envelope-heart{font-size:31px}
 .letter-area>#openLetter{font-size:10px}
 .letter-content{max-height:36svh;padding:10px;font-size:11.5px;line-height:1.45}
 .future .infinity{font-size:55px}
 .future h2{font-size:clamp(25px,7vw,34px);line-height:1.08;margin:6px 0}
 .future p{font-size:12px;line-height:1.4}
 .future-actions{gap:6px;margin-top:9px}
 .future-actions .btn{font-size:9.5px;padding:7px 9px}
 .feedback-inner{padding:13px 10px;border-radius:18px}
 .feedback-decoration{font-size:28px;margin-bottom:3px}
 .feedback-inner .section-kicker{font-size:8.5px;margin-bottom:5px}
 .feedback-inner h2{font-size:clamp(23px,6.2vw,30px);margin-bottom:6px}
 .feedback-lead{font-size:10.5px;line-height:1.34;margin-bottom:9px}
 .feedback-options{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}
 .feedback-option{padding:8px 7px;grid-template-columns:25px 1fr;column-gap:5px;border-radius:11px}
 .feedback-option>span{font-size:17px}
 .feedback-option b{font-size:9px;line-height:1.18}
 .feedback-option small{font-size:7.8px;line-height:1.18}
 .feedback-promise{font-size:9.2px;line-height:1.3;margin-top:7px}
 .feedback-promise strong{font-size:10px;margin-top:2px}
 .feedback-response{font-size:10px;line-height:1.32;margin-top:6px;padding:7px 8px;border-radius:11px}
 .feedback-extra-actions{gap:5px;margin-top:7px}
 .feedback-extra-actions .btn{font-size:8px;padding:6px 7px}
 .feedback-replay{margin-top:7px;font-size:9px}
 .controls{bottom:7px;padding:4px;gap:4px}
 .control-btn{width:33px;height:32px}
 .control-btn.primary{padding:0 10px}
}
@media(max-width:360px){
 .slide{padding:49px 8px 64px}
 .hero h1{font-size:31px}
 .hero-copy{font-size:12px}
 .hero-photos{height:16svh;min-height:112px}
 .polaroid{width:78px}.polaroid img{height:80px}
 .polaroid.two{width:74px}.polaroid.two img{height:75px}
 .polaroid.three{width:77px}.polaroid.three img{height:77px}
 .time-card{padding:7px}.time-card p{font-size:10px}
 .stat-card{padding:7px;min-height:82px}.stat-label{font-size:9.5px}.stat-note{font-size:8.5px}
 .transition-card{padding:7px}.transition-card p{font-size:8.5px}
 .quote-slide{padding:46px 6px 62px}
 .quote-slide .slide-inner{padding:8px 7px 7px}
 .quote-slide .chat-grid{gap:5px}
 .quote-slide .chat-text{font-size:10px;line-height:1.24}
 .quote-slide .chat-head .quote-date{font-size:6.7px}
 .quote-slide .quote-avatar{width:18px;height:18px;flex-basis:18px}
 .feedback-option{grid-template-columns:22px 1fr;padding:7px 6px}
 .feedback-option b{font-size:8.5px}.feedback-option small{font-size:7.5px}
}
@media(max-height:760px) and (min-width:561px){
 .slide{padding-top:50px;padding-bottom:66px}
 .section-head{margin-bottom:10px}
 .section-head h2{font-size:clamp(27px,2.65vw,36px)}
 .section-head p{font-size:13px;line-height:1.42}
 .hero-photos{height:43vh}
 .time-card{padding:11px}
 .time-card p{font-size:12px}
 .stat-card{min-height:100px;padding:11px}
 .night-scene{padding:15px}
 .night-scene p{font-size:12px;line-height:1.4}
 .photo-card img{height:29vh}
 .video-thumb{height:27vh}
 .transition-card{padding:10px}
 .transition-card p,.transition-conclusion p{font-size:10.5px}
 .quote-slide{padding-top:42px;padding-bottom:53px}
 .quote-slide .slide-inner{padding:10px 14px 9px}
 .quote-inner .section-head{margin-bottom:7px}
 .quote-slide .chat-grid{gap:7px}
 .quote-slide .chat-card{min-height:112px;padding:10px 11px 8px}
 .quote-slide .chat-text{font-size:13.5px;line-height:1.32}
 .feedback-inner{padding:15px 20px}
}
@media(max-height:760px) and (max-width:560px){
 .slide{padding-top:46px;padding-bottom:60px}
 .hero-photos{height:14svh;min-height:100px}
 .quote-slide{padding-top:43px;padding-bottom:57px}
 .quote-slide .slide-inner{padding-top:7px;padding-bottom:6px}
 .quote-inner .section-head{margin-bottom:6px}
 .quote-slide .chat-card{padding-top:6px;padding-bottom:5px}
 .quote-slide .chat-text{font-size:9.8px}
 .transition-card p{font-size:8px}
 .envelope{height:130px}
}



/* Точная доводка длинных глав и небольших экранов. */
.timeline-swipe-hint{display:none}
.transition-inner .section-head{max-width:1080px;margin-bottom:8px}
.transition-inner .section-head h2{font-size:clamp(30px,2.7vw,37px);line-height:1.08;margin-bottom:6px}
.transition-inner .section-head p{font-size:13px;line-height:1.38}
.transition-inner .first-message-card{max-width:1080px;padding:11px 16px;margin-bottom:9px}
.transition-inner .first-message-label{font-size:10px;padding:5px 9px;margin-bottom:6px}
.transition-inner .first-message-card .chat-head{margin-bottom:6px}
.transition-inner .first-message-text{font-size:17px;line-height:1.35}
.transition-inner .first-reply{font-size:12px;line-height:1.32;padding:7px 10px;margin-top:7px}
.transition-inner .first-message-note{font-size:10px;line-height:1.28;margin-top:5px}
.transition-inner .transition-grid{gap:9px}
.transition-inner .transition-card{padding:10px 11px}
.transition-inner .transition-emoji{font-size:21px;margin:3px 0}
.transition-inner .transition-card h3{font-size:16px;margin-bottom:5px}
.transition-inner .transition-card blockquote{font-size:12.5px;line-height:1.34;padding:7px 9px;margin-bottom:5px}
.transition-inner .transition-card p{font-size:10.5px;line-height:1.32}
.transition-inner .transition-conclusion{margin-top:8px;padding:9px 12px;gap:8px}
.transition-inner .transition-conclusion b{font-size:12px;margin-bottom:2px}
.transition-inner .transition-conclusion p{font-size:10.5px;line-height:1.32}
.video-thumb{height:min(27vh,225px)}
.carousel-track{padding-top:8px;padding-bottom:12px}
.flame-game{padding:10px 14px;margin-top:8px}
.flame-game-top{gap:9px}
.flame-game-emoji{width:44px;height:44px;flex-basis:44px;font-size:25px}
.flame-game-top b{font-size:15px}
.flame-game-top small{font-size:10.5px;line-height:1.32}
.flame-meter{margin:7px 0 5px}
.flame-game-bottom{font-size:10.5px}
.flame-message{font-size:10px;margin-top:5px}
@media(min-width:851px){
 .quote-slide:has(.chat-card:nth-child(7)) .chat-grid{grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
 .quote-slide:has(.chat-card:nth-child(7)) .chat-card{min-height:116px;padding:10px 11px 9px}
 .quote-slide:has(.chat-card:nth-child(7)) .chat-text{font-size:14px;line-height:1.33}
}
@media(max-width:850px) and (min-width:561px){
 .transition-inner .first-message-card{padding:10px 13px}
 .transition-inner .first-message-text{font-size:15px}
 .transition-inner .transition-card p,.transition-inner .transition-conclusion p{font-size:10px}
 .video-thumb{height:min(25vh,220px)}
}
@media(max-width:560px){
 /* 8 этапов остаются доступными, но показываются по четыре: два ряда карточек с горизонтальным перелистыванием. */
 .timeline-row{
  grid-template-columns:none;
  grid-template-rows:repeat(2,minmax(0,1fr));
  grid-auto-flow:column;
  grid-auto-columns:minmax(44%,1fr);
  gap:7px;
  overflow-x:auto;
  overflow-y:hidden;
  padding:2px 2px 8px;
  scroll-snap-type:x mandatory;
  scrollbar-width:thin;
  scrollbar-color:#e3b2c8 transparent;
  overscroll-behavior-x:contain;
 }
 .timeline-row::-webkit-scrollbar{height:4px}
 .timeline-row::-webkit-scrollbar-thumb{background:#e3b2c8;border-radius:99px}
 .time-card{scroll-snap-align:start;min-height:0;padding:9px 9px 8px}
 .time-date{font-size:9px}
 .time-card h3{font-size:12px;line-height:1.16;margin:5px 0}
 .time-card p{font-size:10.5px;line-height:1.3}
 .timeline-swipe-hint{display:block;text-align:right;color:#ad8498;font-size:9px;margin:1px 5px 0}
 /* Крупные цифры остаются главным элементом; пояснения к ним уже собраны в сноске под сеткой. */
 .stat-note{display:none}
 .stat-card{min-height:78px;padding:8px}
 .stats-grid{gap:6px}
 .stats-foot{font-size:8.5px;line-height:1.25;margin-top:6px}
 .transition-inner .section-head{margin-bottom:8px}
 .transition-inner .section-head h2{font-size:clamp(23px,6vw,27px)}
 .transition-inner .section-head p{font-size:10.5px;line-height:1.28}
 .transition-inner .first-message-card{padding:8px 9px;margin-bottom:6px}
 .transition-inner .first-message-text{font-size:11.5px;line-height:1.28}
 .transition-inner .first-reply{font-size:10px;padding:5px 7px}
 .transition-inner .first-message-note{font-size:8.5px}
 .transition-inner .transition-card p{font-size:8.8px;line-height:1.22}
 .transition-inner .transition-card blockquote{font-size:10px}
 .transition-inner .transition-conclusion{padding:6px 7px;margin-top:5px}
 .transition-inner .transition-conclusion p{font-size:8.7px;line-height:1.2}
 .transition-inner .transition-conclusion b{font-size:9.5px}
}
@media(max-height:760px) and (min-width:561px){
 .transition-inner .section-head{margin-bottom:6px}
 .transition-inner .section-head h2{font-size:31px}
 .transition-inner .section-head p{font-size:12px;line-height:1.3}
 .transition-inner .first-message-card{padding:9px 13px;margin-bottom:7px}
 .transition-inner .first-message-text{font-size:16px;line-height:1.3}
 .transition-inner .first-reply{font-size:11px;padding:6px 9px;margin-top:5px}
 .transition-inner .first-message-note{font-size:9.5px;margin-top:4px}
 .transition-inner .transition-card{padding:8px 9px}
 .transition-inner .transition-card p,.transition-inner .transition-conclusion p{font-size:9.8px;line-height:1.25}
 .transition-inner .transition-conclusion{padding:7px 10px;margin-top:6px}
 .video-thumb{height:min(24vh,190px)}
 .flame-game{padding:8px 12px;margin-top:6px}
 .flame-game-top small{font-size:10px}
 .flame-game-emoji{width:38px;height:38px;flex-basis:38px}
}



/* Ленты карточек для мобильных: больше ширины — крупнее и легче читать сообщения. */
@media(max-width:560px){
 .timeline-row{
  grid-template-rows:none;
  grid-auto-flow:column;
  grid-auto-columns:minmax(82%,1fr);
  overflow-x:auto;
 }
 .time-card{padding:10px 11px;border-radius:15px}
 .time-date{font-size:10px}
 .time-card h3{font-size:14px;line-height:1.2;margin:6px 0}
 .time-card p{font-size:12px;line-height:1.36}
 .timeline-swipe-hint{font-size:9.5px;margin-top:3px}
 .transition-grid{
  display:grid;
  grid-template-columns:none;
  grid-template-rows:1fr;
  grid-auto-flow:column;
  grid-auto-columns:minmax(84%,1fr);
  overflow-x:auto;
  overflow-y:hidden;
  gap:8px;
  padding:2px 2px 7px;
  scroll-snap-type:x mandatory;
  scrollbar-width:thin;
  scrollbar-color:#e3b2c8 transparent;
  overscroll-behavior-x:contain;
 }
 .transition-grid::-webkit-scrollbar{height:4px}
 .transition-grid::-webkit-scrollbar-thumb{background:#e3b2c8;border-radius:99px}
 .transition-card{scroll-snap-align:start;padding:10px 11px}
 .transition-date{font-size:9px}
 .transition-emoji{font-size:20px;margin:4px 0}
 .transition-card h3{font-size:13px;line-height:1.2;margin-bottom:5px}
 .transition-card blockquote{font-size:12px;line-height:1.34;padding:7px 8px;margin-bottom:6px}
 .transition-card p{font-size:10.5px;line-height:1.34}
 .transition-swipe-hint,.quote-swipe-hint{display:block;text-align:right;color:#ad8498;font-size:9px;margin:1px 5px 0}
 .quote-slide .chat-grid{
  display:flex;
  gap:8px;
  overflow-x:auto;
  overflow-y:hidden;
  padding:2px 3px 8px;
  scroll-snap-type:x mandatory;
  scrollbar-width:thin;
  scrollbar-color:#e3b2c8 transparent;
  overscroll-behavior-x:contain;
 }
 .quote-slide .chat-grid::-webkit-scrollbar{height:4px}
 .quote-slide .chat-grid::-webkit-scrollbar-thumb{background:#e3b2c8;border-radius:99px}
 .quote-slide .chat-card{flex:0 0 82%;width:82%;min-height:132px;padding:10px 11px 9px;border-radius:15px;scroll-snap-align:start}
 .quote-slide .chat-head{gap:6px;margin-bottom:6px;padding-right:24px}
 .quote-slide .quote-avatar{width:26px;height:26px;flex-basis:26px;font-size:12px;border-radius:9px}
 .quote-slide .chat-head b{font-size:11px}
 .quote-slide .chat-head .quote-date{font-size:8px;max-width:48%}
 .quote-slide .chat-card:after{font-size:9px;right:6px;top:6px}
 .quote-slide .chat-text{font-size:12.5px;line-height:1.38;padding:0 2px 6px}
 .quote-slide .chat-card-foot{font-size:7.8px;padding-top:5px}
 .quote-slide .chat-spark{font-size:10px}
 .quote-save{font-size:8.8px;padding:5px 7px;margin-top:5px}
 .quote-swipe-hint{margin-bottom:2px}
 .flame-game{padding:8px 9px;margin-top:7px}
 .flame-game-top small{font-size:9px;line-height:1.25}
 .flame-game-emoji{width:33px;height:33px;flex-basis:33px;font-size:18px}
 .flame-game-bottom{font-size:9px}
 .flame-message{font-size:8.5px;margin-top:3px;min-height:10px}
}
@media(max-height:760px) and (max-width:560px){
 .transition-grid{grid-auto-columns:minmax(84%,1fr)}
 .quote-slide .chat-card{min-height:120px}
 .flame-game{padding:7px 8px;margin-top:5px}
 .flame-game-top small{font-size:8.7px}
 .flame-game-emoji{width:30px;height:30px;flex-basis:30px}
}


@media(max-height:820px) and (min-width:561px){
 .quote-slide{padding-top:48px;padding-bottom:58px}
 .quote-slide .slide-inner{padding:12px 16px 10px}
 .quote-inner .section-head{margin-bottom:8px}
 .quote-slide .chat-grid{gap:8px 9px}
 .quote-slide .chat-card{min-height:108px;padding:10px 11px 8px}
 .quote-slide .chat-text{font-size:13.5px;line-height:1.32}
 .quote-bottomline{margin-top:7px;padding:7px 10px}
}

/* Финальная подстройка читаемости: основной текст крупнее, служебные подписи остаются вторичными. */
@media (min-width:561px){
 .transition-inner .transition-card p{font-size:12px;line-height:1.42}
 .transition-inner .transition-conclusion p{font-size:12px;line-height:1.45}
 .transition-inner .first-message-note{font-size:11.5px}
}
@media (max-width:560px){
 .quote-slide .chat-text{font-size:13.5px;line-height:1.4}
 .quote-slide .chat-head .quote-date{font-size:8.6px}
 .quote-slide .chat-card-foot{font-size:8.2px}
 .quote-save{font-size:9.2px}
 .transition-inner .section-head p{font-size:11.5px;line-height:1.34}
 .transition-inner .first-message-text{font-size:12.3px;line-height:1.3}
 .transition-inner .first-reply{font-size:10.5px;line-height:1.28}
 .transition-inner .first-message-note{font-size:9.5px;line-height:1.25}
 .transition-inner .transition-card p{font-size:11.2px;line-height:1.34}
 .transition-inner .transition-card blockquote{font-size:11.5px;line-height:1.3}
 .transition-inner .transition-conclusion p{font-size:10.5px;line-height:1.28}
 .transition-inner .transition-conclusion b{font-size:10.5px}
 .stats-foot{font-size:9px;line-height:1.3}
}


/* Для самых узких телефонов: читаемость важнее плотности, поэтому служебные подписи тоже не мельчим. */
@media (max-width:360px){
 .section-head p{font-size:10.5px;line-height:1.34}
 .slide-footnote{font-size:9px;line-height:1.3;margin-top:7px}
 .hero-copy{font-size:11px;line-height:1.42}
 .hero-note{font-size:9px}
 .time-date{font-size:8.8px}
 .time-card h3{font-size:12px;line-height:1.18}
 .time-card p{font-size:10.2px;line-height:1.3}
 .stat-label{font-size:10px;line-height:1.22}
 .stats-foot{font-size:9px;line-height:1.28}
 .night-scene h3{font-size:19px}
 .night-scene p{font-size:10.2px;line-height:1.35}
 .night-actions .btn{font-size:9px}
 .night-widget small,.cute-mini-note{font-size:9px}
 .gallery-actions .btn,.favorite-counter{font-size:9px}
 .photo-card span{font-size:9px}
 .video-info strong{font-size:12px}
 .video-info span{font-size:9px;line-height:1.3}
 .flame-game-top b{font-size:12px}
 .flame-game-top small{font-size:9px;line-height:1.3}
 .flame-game-bottom,.flame-game-bottom .btn,.flame-message{font-size:9px}
 .flame-game{padding:7px 8px;margin-top:5px}
 .video-thumb{height:17svh;max-height:120px}
 .carousel-track{padding-top:4px;padding-bottom:7px}
 .timeline-swipe-hint,.transition-swipe-hint,.quote-swipe-hint{font-size:9px}
 .quote-chapter-tag,.quote-count{font-size:8.3px;padding:4px 6px}
 .quote-inner .section-head p{font-size:10.5px;line-height:1.3}
 .quote-slide .chat-head b{font-size:9.5px}
 .quote-slide .chat-card-foot{font-size:8.2px}
 .quote-save{font-size:9.2px}
 .quote-bottomline{font-size:8.5px;line-height:1.2}
 .quote-bottomline .btn{font-size:8.5px}
 .achievement-card strong{font-size:11px;line-height:1.18}
 .achievement-card small,.achievement-detail{font-size:8.5px;line-height:1.25}
 .game-step{font-size:9px}
 .game-question{font-size:18px}
 .answer{font-size:10.5px;padding:8px 9px}
 .game-feedback{font-size:10px;line-height:1.3}
 .secret-hint{font-size:10px;line-height:1.38}
 .letter-content{font-size:11px;line-height:1.5}
 .future p{font-size:11px;line-height:1.4}
 .future-actions .btn{font-size:10px}
 .feedback-inner .section-kicker{font-size:9px}
 .feedback-lead{font-size:10px;line-height:1.35}
 .feedback-option b{font-size:9.3px;line-height:1.2}
 .feedback-option small{font-size:8.4px;line-height:1.2}
 .feedback-promise{font-size:9.2px;line-height:1.3}
 .feedback-promise strong{font-size:10px}
 .feedback-response{font-size:10px;line-height:1.34}
 #slide-transition{padding-top:47px;padding-bottom:62px}
 #slide-transition .section-head{margin-bottom:8px}
 #slide-transition .section-head h2{font-size:23px;line-height:1.12}
 #slide-transition .section-head p{font-size:10.5px;line-height:1.34}
 #slide-transition .first-message-card{padding:8px 9px;margin-bottom:6px}
 #slide-transition .first-message-label{font-size:8.5px;padding:4px 6px;margin-bottom:4px}
 #slide-transition .first-message-text{font-size:11.5px;line-height:1.28}
 #slide-transition .first-reply{font-size:9.8px;line-height:1.23;padding:5px 7px;margin-top:4px}
 #slide-transition .first-message-note{font-size:8.5px;line-height:1.2;margin-top:4px}
 #slide-transition .transition-grid{gap:5px}
 #slide-transition .transition-card{padding:8px}
 #slide-transition .transition-card h3{font-size:12px;line-height:1.16;margin-bottom:4px}
 #slide-transition .transition-card blockquote{font-size:10px;line-height:1.24;padding:5px 6px;margin-bottom:4px}
 #slide-transition .transition-card p{font-size:9.5px;line-height:1.26}
 #slide-transition .transition-emoji{font-size:16px;margin:2px 0}
 #slide-transition .transition-date{font-size:7.5px}
 #slide-transition .transition-conclusion{padding:6px 7px;margin-top:5px;gap:5px}
 #slide-transition .transition-conclusion b{font-size:9.5px}
 #slide-transition .transition-conclusion p{font-size:8.8px;line-height:1.2}
}




/* Версия 8.3 — дополнительная милота: бантики, мягкие акценты и бережные анимации. */
:root{
 --cute-blush:#fff0f6;
 --cute-lilac:#f2edfb;
 --cute-line:#f0d7e4;
 --cute-shadow:0 12px 30px rgba(190,126,157,.12);
}
.brand{position:relative;overflow:visible}
.brand-mark{animation:cuteBob 3.8s ease-in-out infinite;filter:drop-shadow(0 3px 5px rgba(198,126,159,.16))}
@keyframes cuteBob{0%,100%{transform:translateY(0) rotate(-2deg)}50%{transform:translateY(-3px) rotate(3deg)}}
#progress span{position:relative;border-radius:0 99px 99px 0}
#progress span:after{content:'♥';position:absolute;right:-8px;top:-7px;color:#dc94b2;font-size:13px;line-height:1;text-shadow:0 2px 6px rgba(190,126,157,.2)}
.section-kicker{display:table;margin-left:auto;margin-right:auto;padding:6px 12px;border:1px solid rgba(239,211,225,.9);border-radius:999px;background:linear-gradient(135deg,rgba(255,244,249,.95),rgba(247,242,253,.92));box-shadow:0 4px 12px rgba(196,139,166,.07);letter-spacing:.11em}
.section-kicker:before{content:'♡';display:inline-block;margin-right:7px;color:#d28cab;font-size:1.15em;vertical-align:-.03em}
.section-head h2:after,.feedback-inner h2:after,.future h2:after{content:' ♡';display:inline-block;color:#dfa0bb;font-family:Georgia,serif;font-size:.58em;vertical-align:.12em;text-shadow:0 2px 8px rgba(216,147,178,.18)}
.time-card,.stat-card,.achievement-card,.transition-card,.photo-card,.video-card,.game-box,.secret-box,.feedback-option{transition:transform .24s ease,box-shadow .24s ease,border-color .24s ease}
.time-card:after,.stat-card:after,.achievement-card:after,.transition-card:after{content:'♡';position:absolute;top:9px;right:13px;color:rgba(210,139,171,.46);font-family:Georgia,serif;font-size:20px;line-height:1;pointer-events:none}
.time-card:hover,.stat-card:hover,.transition-card:hover{transform:translateY(-4px);box-shadow:0 17px 34px rgba(174,112,144,.15)}
.stat-card:after{content:'✦';font-size:15px;color:rgba(192,163,218,.65)}
.achievement-card{position:relative;overflow:hidden}
.achievement-card:after{content:'🎀';top:7px;right:9px;font-size:15px;opacity:.34}
.achievement-card.open{border-color:#e4b7ca;box-shadow:0 15px 32px rgba(186,123,154,.16)}
.polaroid{overflow:visible}
.polaroid:before{content:'';position:absolute;z-index:4;top:-7px;left:calc(50% - 27px);width:54px;height:17px;border-radius:3px;background:rgba(246,205,222,.78);box-shadow:0 2px 5px rgba(175,118,146,.08);transform:rotate(-4deg)}
.photo-card:before{content:'🎀';position:absolute;z-index:3;top:-11px;left:50%;transform:translateX(-50%) rotate(-7deg);font-size:17px;filter:drop-shadow(0 2px 3px rgba(170,110,140,.18));pointer-events:none}
.photo-card{overflow:visible}
.photo-card:hover{box-shadow:0 17px 34px rgba(158,101,132,.2)}
.video-card:hover{transform:translateY(-5px) rotate(-.35deg);box-shadow:0 17px 34px rgba(158,101,132,.16)}
.play{animation:playPulse 2.8s ease-in-out infinite}
@keyframes playPulse{0%,100%{box-shadow:0 0 0 0 rgba(222,151,181,.24)}50%{box-shadow:0 0 0 9px rgba(222,151,181,0)}}
.btn,.top-btn,.quest-toggle,.control-btn,.carousel-controls button,.secret-heart,.feedback-option{transition:transform .2s ease,box-shadow .2s ease,filter .2s ease}
.btn:active,.top-btn:active,.quest-toggle:active,.control-btn:active,.carousel-controls button:active,.secret-heart:active,.feedback-option:active{transform:scale(.96)}
.secret-heart{filter:drop-shadow(0 5px 8px rgba(201,124,159,.12))}
.secret-heart:hover{transform:translateY(-4px) rotate(-5deg)}
.envelope{filter:drop-shadow(0 12px 18px rgba(186,121,153,.13))}
.night-widget{position:relative;overflow:hidden}
.night-widget:after{content:'♡';position:absolute;right:13px;top:10px;color:rgba(207,163,207,.5);font-size:23px;animation:softBeat 2.6s ease-in-out infinite}
@keyframes softBeat{0%,100%{transform:scale(.92)}50%{transform:scale(1.13)}}
.quote-slide .chat-card{box-shadow:0 10px 24px rgba(166,112,140,.1)}
.quote-slide .chat-card:hover{box-shadow:0 16px 31px rgba(166,112,140,.17)}
.letter-area .section-head h2:after{content:' 💗';font-family:Arial,sans-serif;font-size:.5em;vertical-align:.15em}
.feedback-decoration{animation:cuteBob 3.4s ease-in-out infinite}

/* Маленькая обнимашка доступна с любого слайда. На телефоне остаётся компактной. */
.hug-fab{position:fixed;z-index:118;left:20px;bottom:18px;min-height:50px;display:flex;align-items:center;gap:8px;padding:8px 15px 8px 10px;border:1px solid rgba(238,205,221,.96);border-radius:18px;background:rgba(255,250,253,.94);backdrop-filter:blur(14px);color:#a76d88;font-size:12px;font-weight:900;box-shadow:0 9px 24px rgba(173,112,145,.17);transition:transform .22s ease,box-shadow .22s ease;animation:hugFloat 4.2s ease-in-out infinite}
.hug-fab>span:first-child{width:32px;height:32px;display:grid;place-items:center;border-radius:11px;background:linear-gradient(145deg,#ffe8f0,#f1eafb);font-size:20px}
.hug-fab i{font-style:normal;color:#df94b2;font-size:15px;margin-left:1px}
.hug-fab:before{content:'';position:absolute;inset:-4px;border:1px solid rgba(225,166,191,.45);border-radius:21px;animation:hugRing 3s ease-out infinite;pointer-events:none}
.hug-fab:hover{transform:translateY(-4px) rotate(-1deg);box-shadow:0 15px 30px rgba(173,112,145,.24)}
.hug-fab:active{transform:scale(.95)}
@keyframes hugFloat{0%,100%{translate:0 0}50%{translate:0 -4px}}
@keyframes hugRing{0%{opacity:.7;transform:scale(.98)}100%{opacity:0;transform:scale(1.12)}}
.hug-pop{z-index:950;font-size:clamp(18px,3vw,26px);max-width:38px;animation:hugPop 1.25s cubic-bezier(.16,.72,.28,1) forwards}
@keyframes hugPop{0%{opacity:0;transform:translate(0,12px) scale(.5) rotate(-12deg)}18%{opacity:1;transform:translate(0,0) scale(1.16) rotate(8deg)}100%{opacity:0;transform:translate(var(--dx),var(--dy,-105px)) scale(.82) rotate(18deg)}}

/* Нежные наклейки на фоне глав: остаются за содержимым и не мешают чтению. */
.deck .slide:before,.deck .slide:after{z-index:0;opacity:.2;filter:drop-shadow(0 4px 6px rgba(190,126,157,.12));pointer-events:none}
.deck .slide:nth-of-type(5n+1):before{content:'🎀';font-size:clamp(20px,2.4vw,31px);top:15%;left:4%;animation:floaty 5.3s ease-in-out infinite}
.deck .slide:nth-of-type(5n+2):before{content:'🌷';font-size:clamp(19px,2.2vw,29px);top:17%;left:4%;animation:floaty 5.8s ease-in-out infinite -1s}
.deck .slide:nth-of-type(5n+3):before{content:'🧸';font-size:clamp(19px,2.2vw,28px);top:14%;left:4%;animation:floaty 5s ease-in-out infinite -2s}
.deck .slide:nth-of-type(5n+4):before{content:'🍓';font-size:clamp(19px,2.2vw,28px);top:15%;left:4%;animation:floaty 5.5s ease-in-out infinite -1.5s}
.deck .slide:nth-of-type(5n):before{content:'🫧';font-size:clamp(20px,2.4vw,31px);top:15%;left:4%;animation:floaty 5.2s ease-in-out infinite -.7s}
.deck .slide:after{content:'♡';right:4%;bottom:14%;font-family:Georgia,serif;font-size:clamp(26px,3vw,38px);color:#dfa4bd;animation:softBeat 3.8s ease-in-out infinite}
@media(max-width:560px){
 .hug-fab{left:10px;bottom:12px;width:46px;height:46px;min-height:46px;padding:5px;justify-content:center;border-radius:16px;gap:0}
 .hug-fab>span:first-child{width:34px;height:34px;font-size:19px}
 .hug-fab-text,.hug-fab i{display:none}
 .hug-fab:before{inset:-3px;border-radius:19px}
 .deck .slide:before{left:8px;top:12%;font-size:19px;opacity:.14}
 .deck .slide:after{right:7px;bottom:12%;font-size:25px;opacity:.14}
 .section-kicker{padding:5px 9px;font-size:10px;max-width:100%;line-height:1.25}
}
@media(max-width:360px){.hug-fab{left:8px;bottom:9px;width:42px;height:42px;min-height:42px}.hug-fab>span:first-child{width:31px;height:31px;font-size:17px}}
@media(prefers-reduced-motion:reduce){.brand-mark,.play,.night-widget:after,.feedback-decoration,.hug-fab,.hug-fab:before{animation:none!important}}


/* Версия 8.4 — словарь дружбы в родном стиле НА СВЯЗИ: пастель, сердечки и карточки проекта. */
.dictionary-slide .dictionary-inner{width:min(1160px,100%)}
.dictionary-slide .section-head{margin-bottom:clamp(12px,1.8vh,19px)}
.dictionary-slide .section-head h2{font-size:clamp(30px,3.55vw,43px)}
.dictionary-slide .section-head p{font-size:clamp(12px,1vw,14px);line-height:1.55}
.dictionary-cover-board{position:relative;overflow:hidden;padding:clamp(18px,2.4vw,27px);border:1px solid rgba(240,216,228,.95);border-radius:28px;background:linear-gradient(135deg,rgba(255,255,255,.95),rgba(255,242,248,.94) 58%,rgba(243,239,251,.96));box-shadow:var(--shadow)}
.dictionary-cover-board:before{content:'♡';position:absolute;right:24px;top:3px;color:rgba(222,160,185,.25);font-family:Georgia,serif;font-size:clamp(70px,9vw,120px);line-height:1;transform:rotate(12deg);pointer-events:none}
.dictionary-cover-ribbon{display:inline-flex;align-items:center;gap:8px;padding:7px 12px;border:1px solid var(--line);border-radius:99px;background:#fff;color:#b27693;font-size:10px;font-weight:900;letter-spacing:.1em}
.dictionary-cover-ribbon b{font-size:15px}
.dictionary-cover-title{position:relative;margin:14px 0 6px;font-family:Georgia,'Times New Roman',serif;color:#9e607e;font-size:clamp(27px,4vw,43px);line-height:1.08}
.dictionary-cover-copy{position:relative;max-width:760px;margin:0;color:var(--muted);font-size:13px;line-height:1.6}
.dictionary-cover-stats{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:18px}
.dictionary-cover-stat{display:flex;align-items:center;gap:10px;min-width:0;padding:11px 13px;border:1px solid rgba(240,216,228,.85);border-radius:17px;background:rgba(255,255,255,.82)}
.dictionary-cover-stat strong{font-family:Georgia,serif;font-size:clamp(23px,2.7vw,32px);line-height:1;color:#c77d9d}
.dictionary-cover-stat span{font-size:10px;line-height:1.3;color:#987b8d;font-weight:800}
.dictionary-index{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:14px}
.dictionary-index-card{display:flex;align-items:center;gap:11px;min-width:0;text-align:left;padding:13px 15px;border:1px solid var(--line);border-radius:18px;background:rgba(255,255,255,.88);color:var(--ink);box-shadow:0 8px 20px rgba(183,112,146,.08);transition:transform .2s,box-shadow .2s}
.dictionary-index-card:hover{transform:translateY(-3px);box-shadow:0 13px 25px rgba(183,112,146,.15)}
.dictionary-index-no{display:grid;place-items:center;flex:0 0 34px;width:34px;height:34px;border-radius:12px;background:linear-gradient(145deg,#ffe6ef,#eee7fa);color:#b27693;font-family:Georgia,serif;font-weight:900}
.dictionary-index-card b{display:block;color:#9e607e;font-size:12px;line-height:1.25}
.dictionary-index-card small{display:block;margin-top:3px;color:#ac91a1;font-size:9px;font-weight:700}
.dictionary-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;align-items:stretch}
.dictionary-grid.dictionary-grid-three{grid-template-columns:repeat(3,minmax(0,1fr))}
.dictionary-entry{position:relative;display:flex;flex-direction:column;min-width:0;padding:14px 15px 12px;border:1px solid var(--line);border-radius:22px;background:linear-gradient(145deg,rgba(255,255,255,.96),rgba(255,245,249,.95));box-shadow:0 9px 23px rgba(183,112,146,.09);overflow:hidden}
.dictionary-entry:nth-child(3n+2){background:linear-gradient(145deg,rgba(255,255,255,.96),rgba(247,243,253,.97));border-color:#e8dff1}
.dictionary-entry:nth-child(3n){background:linear-gradient(145deg,rgba(255,255,255,.96),rgba(243,249,245,.96));border-color:#dcebe1}
.dictionary-entry-top{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:7px}
.dictionary-entry-index{color:#c28aa5;font-size:9px;font-weight:900;letter-spacing:.11em}
.dictionary-entry-count{display:inline-flex;align-items:center;white-space:nowrap;padding:5px 9px;border-radius:99px;background:#fff0f5;color:#b77996;font-size:9px;font-weight:900}
.dictionary-entry h3{margin:0 0 5px;color:#a46684;font-family:Georgia,'Times New Roman',serif;font-size:clamp(19px,2vw,25px);line-height:1.12;overflow-wrap:anywhere}
.dictionary-entry-meaning{margin:0;color:#947c8c;font-size:11px;line-height:1.42}
.dictionary-entry-voices{display:flex;flex-wrap:wrap;gap:5px;margin:8px 0 7px}
.dictionary-entry-voices span{padding:4px 7px;border-radius:99px;background:rgba(255,255,255,.76);border:1px solid rgba(238,216,228,.8);color:#a1748d;font-size:8.5px;font-weight:900}
.dictionary-examples{display:grid;gap:6px;margin-top:auto}
.dictionary-example{min-width:0;padding:7px 9px 8px;border:1px solid rgba(239,216,228,.85);border-left:3px solid #e6aac3;border-radius:12px;background:rgba(255,255,255,.76)}
.dictionary-example.from-svyaz{border-left-color:#c4addd;background:rgba(255,255,255,.8)}
.dictionary-example-head{display:flex;justify-content:space-between;align-items:center;gap:6px;margin-bottom:3px}
.dictionary-example-author{display:inline-flex;align-items:center;gap:4px;color:#a66e89;font-size:9px;font-weight:900}
.dictionary-example-author .mark{font-size:12px}
.dictionary-example time{flex:0 0 auto;color:#b49aaa;font-size:8px;white-space:nowrap}
.dictionary-example p{margin:0;color:#76576a;font-family:Georgia,'Times New Roman',serif;font-size:11px;line-height:1.35;overflow-wrap:anywhere}
.dictionary-swipe-note{display:none;text-align:right;color:#b38ca1;font-size:9px;margin:5px 5px 0}
.dictionary-source-note{margin:9px auto 0;text-align:center;color:#b18da0;font-size:9px;line-height:1.4}
.dictionary-bottom-mark{color:#c987a5;font-size:12px}
body.night .dictionary-cover-board,body.night .dictionary-index-card,body.night .dictionary-cover-stat,body.night .dictionary-entry{background:rgba(61,49,68,.96);border-color:rgba(255,255,255,.13);color:#f2dfe9}
body.night .dictionary-cover-title,body.night .dictionary-index-card b,body.night .dictionary-entry h3{color:#f0cadd}
body.night .dictionary-cover-copy,body.night .dictionary-entry-meaning,body.night .dictionary-entry-voices span,body.night .dictionary-source-note{color:#c9afbf}
body.night .dictionary-example,body.night .dictionary-entry-voices span{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.13)}
body.night .dictionary-example p{color:#f1dce8}
body.night .dictionary-example-author{color:#e5bfd1}
@media(max-width:850px) and (min-width:561px){
 .dictionary-slide .section-head{margin-bottom:12px}
 .dictionary-entry{padding:12px}
 .dictionary-entry h3{font-size:19px}
 .dictionary-entry-meaning{font-size:10.5px}
 .dictionary-example p{font-size:10.5px}
 .dictionary-index{gap:8px}
 .dictionary-index-card{padding:10px}
}
@media(max-width:560px){
 .dictionary-slide{padding-top:62px;padding-bottom:85px}
 .dictionary-slide .section-head{margin-bottom:10px}
 .dictionary-slide .section-head h2{font-size:27px}
 .dictionary-slide .section-head p{font-size:11px;line-height:1.45}
 .dictionary-cover-board{padding:14px;border-radius:21px}
 .dictionary-cover-ribbon{font-size:8px;padding:6px 9px}
 .dictionary-cover-title{font-size:27px;margin:9px 0 5px}
 .dictionary-cover-copy{font-size:11px;line-height:1.45}
 .dictionary-cover-stats{gap:6px;margin-top:11px}
 .dictionary-cover-stat{padding:8px 7px;border-radius:13px;gap:6px;align-items:flex-start;flex-direction:column}
 .dictionary-cover-stat strong{font-size:22px}
 .dictionary-cover-stat span{font-size:8px;line-height:1.2}
 .dictionary-index{gap:5px;margin-top:8px;grid-template-columns:repeat(3,minmax(0,1fr))}
 .dictionary-index-card{min-height:88px;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:7px 4px;border-radius:13px;gap:4px}
 .dictionary-index-no{width:26px;height:26px;flex-basis:26px;border-radius:9px;font-size:11px}
 .dictionary-index-card b{font-size:8.5px;line-height:1.15}
 .dictionary-index-card small{font-size:7px;line-height:1.1;margin-top:2px}
 .dictionary-grid,.dictionary-grid.dictionary-grid-three{display:flex;gap:8px;overflow-x:auto;overflow-y:hidden;padding:2px 2px 9px;scroll-snap-type:x mandatory;overscroll-behavior-x:contain;scrollbar-width:thin;scrollbar-color:#e3b2c8 transparent}
 .dictionary-grid::-webkit-scrollbar{height:4px}
 .dictionary-grid::-webkit-scrollbar-thumb{background:#e3b2c8;border-radius:99px}
 .dictionary-entry{flex:0 0 88%;width:88%;max-width:88%;min-height:0;padding:12px;border-radius:17px;scroll-snap-align:start}
 .dictionary-entry-top{margin-bottom:6px}
 .dictionary-entry h3{font-size:21px;margin-bottom:5px}
 .dictionary-entry-meaning{font-size:11px;line-height:1.4}
 .dictionary-entry-voices{margin:7px 0 6px;gap:4px}
 .dictionary-entry-voices span{font-size:8px;padding:4px 6px}
 .dictionary-examples{gap:5px}
 .dictionary-example{padding:7px 8px;border-radius:10px}
 .dictionary-example-author{font-size:9px}
 .dictionary-example time{font-size:7.5px}
 .dictionary-example p{font-size:11px;line-height:1.32}
 .dictionary-swipe-note{display:block;font-size:8.5px;margin-top:3px}
 .dictionary-source-note{font-size:8px;margin-top:7px}
}
@media(max-width:360px){
 .dictionary-cover-title{font-size:24px}
 .dictionary-cover-copy{font-size:10px}
 .dictionary-cover-stat strong{font-size:20px}
 .dictionary-entry{flex-basis:91%;width:91%;max-width:91%;padding:10px}
 .dictionary-entry h3{font-size:19px}
 .dictionary-entry-meaning{font-size:10.5px}
 .dictionary-example p{font-size:10.5px}
}

@media(max-height:800px) and (min-width:561px){
 #slide-dictionary-rituals .section-head,#slide-dictionary-reactions .section-head{margin-bottom:8px}
 #slide-dictionary-rituals .dictionary-entry,#slide-dictionary-reactions .dictionary-entry{padding:10px 12px 9px}
 #slide-dictionary-rituals .dictionary-entry-voices,#slide-dictionary-reactions .dictionary-entry-voices{margin:5px 0 4px}
 #slide-dictionary-rituals .dictionary-example,#slide-dictionary-reactions .dictionary-example{padding:5px 8px}
 #slide-dictionary-rituals .dictionary-example p,#slide-dictionary-reactions .dictionary-example p{font-size:10px;line-height:1.28}
 #slide-dictionary-rituals .dictionary-source-note,#slide-dictionary-reactions .dictionary-source-note{margin-top:5px}
}


/* Карта созвонов — ночная глава в родной палитре НА СВЯЗИ */
.calls-slide .slide-inner{width:min(1120px,100%)}
.calls-slide .section-head{margin-bottom:clamp(10px,1.6vh,18px)}
.calls-slide .section-head h2{font-size:clamp(29px,3.5vw,43px)}
.calls-board{position:relative;display:grid;grid-template-columns:minmax(0,1.2fr) minmax(270px,.8fr);gap:clamp(12px,2vw,22px);padding:clamp(14px,2vw,22px);border:1px solid rgba(222,207,242,.85);border-radius:28px;background:linear-gradient(145deg,rgba(34,31,72,.97),rgba(67,57,105,.96) 58%,rgba(112,82,132,.95));box-shadow:0 18px 48px rgba(89,66,125,.2);overflow:hidden;color:#fff}
.calls-board:before,.calls-board:after{content:'✦';position:absolute;color:rgba(255,255,255,.32);pointer-events:none}.calls-board:before{top:14px;right:24px;font-size:28px}.calls-board:after{bottom:14px;left:20px;font-size:20px}
.calls-sky{position:relative;min-height:clamp(310px,43vh,440px);border:1px solid rgba(255,255,255,.14);border-radius:22px;background:radial-gradient(ellipse at 50% 45%,rgba(196,166,224,.19),transparent 58%),linear-gradient(160deg,rgba(20,25,61,.85),rgba(73,57,105,.55));overflow:hidden}
.calls-sky:before{content:'';position:absolute;inset:0;background-image:radial-gradient(1px 1px at 12% 18%,#fff 98%,transparent),radial-gradient(2px 2px at 78% 15%,#f8d7e8 98%,transparent),radial-gradient(1px 1px at 64% 77%,#fff 98%,transparent),radial-gradient(1px 1px at 27% 82%,#fff 98%,transparent),radial-gradient(1px 1px at 91% 61%,#fff 98%,transparent),radial-gradient(1px 1px at 45% 28%,#fff 98%,transparent);background-size:100% 100%;opacity:.8}
.calls-constellation{position:absolute;inset:4% 3%;width:94%;height:92%;overflow:visible}
.calls-constellation path{fill:none;stroke:rgba(227,204,248,.38);stroke-width:1.2;stroke-dasharray:3 7}
.call-star{position:absolute;z-index:2;display:grid;place-items:center;width:clamp(30px,3vw,39px);height:clamp(30px,3vw,39px);padding:0;border:1px solid rgba(255,255,255,.5);border-radius:50%;background:radial-gradient(circle,#fff 0 10%,#f5c8e1 18%,#c6a9ec 45%,rgba(188,155,228,.22) 72%);box-shadow:0 0 0 5px rgba(226,198,245,.08),0 0 22px rgba(242,198,232,.55);color:#4b3b6a;font-size:10px;font-weight:1000;cursor:pointer;transform:translate(-50%,-50%);transition:transform .2s,box-shadow .2s}
.call-star:hover,.call-star.active{transform:translate(-50%,-50%) scale(1.2);box-shadow:0 0 0 8px rgba(255,222,241,.13),0 0 30px rgba(255,205,235,.9)}
.call-star.active:after{content:'';position:absolute;inset:-7px;border:1px solid rgba(255,231,247,.7);border-radius:50%;animation:callPulse 1.8s ease-out infinite}
@keyframes callPulse{0%{transform:scale(.75);opacity:.8}100%{transform:scale(1.6);opacity:0}}
.calls-sky-caption{position:absolute;left:15px;bottom:12px;color:rgba(255,255,255,.68);font-size:10px;font-weight:800;letter-spacing:.08em;text-transform:uppercase}
.calls-detail{position:relative;display:flex;flex-direction:column;justify-content:center;min-width:0;padding:clamp(15px,2vw,22px);border:1px solid rgba(255,255,255,.2);border-radius:22px;background:linear-gradient(155deg,rgba(255,255,255,.15),rgba(255,255,255,.07));backdrop-filter:blur(8px)}
.calls-detail-kicker{color:#f5cbe3;font-size:10px;font-weight:1000;letter-spacing:.13em;text-transform:uppercase}
.calls-detail h3{margin:8px 0 3px;color:#fff;font-family:Georgia,serif;font-size:clamp(22px,2.4vw,31px);line-height:1.12}
.calls-detail-time{color:#e4c9f1;font-size:13px;font-weight:900}
.calls-detail blockquote{margin:16px 0 10px;padding:12px 14px;border-left:3px solid #f1b9d8;border-radius:0 13px 13px 0;background:rgba(255,255,255,.1);color:#fff;font-family:Georgia,serif;font-size:clamp(14px,1.25vw,17px);line-height:1.45}
.calls-detail-note{margin:0;color:rgba(255,255,255,.78);font-size:12px;line-height:1.55}
.calls-detail-author{margin-top:12px;color:#f5d6e9;font-size:10px;font-weight:900}
.calls-detail-nav{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:16px}
.calls-detail-nav button{border:1px solid rgba(255,255,255,.24);border-radius:99px;background:rgba(255,255,255,.12);color:#fff;padding:8px 12px;font-size:11px;font-weight:900}
.calls-detail-nav span{color:rgba(255,255,255,.7);font-size:10px;font-weight:800}
.calls-footnote{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:12px;color:#a98eaa;font-size:10px;line-height:1.45}
.calls-footnote b{color:#b77d9a}
@media(max-width:760px){.calls-slide{padding-top:58px;padding-bottom:72px;justify-content:flex-start}.calls-slide .section-head{margin-bottom:10px}.calls-slide .section-head h2{font-size:clamp(25px,6.8vw,34px);margin-bottom:6px}.calls-slide .section-head p{font-size:11px;line-height:1.42}.calls-board{grid-template-columns:1fr;padding:9px;gap:8px}.calls-sky{min-height:210px}.calls-detail{padding:11px}.calls-detail h3{font-size:22px;margin:5px 0 2px}.calls-detail blockquote{font-size:13px;line-height:1.35;margin:7px 0 5px;padding:8px 10px}.calls-detail-note{font-size:10px;line-height:1.35}.calls-detail-author{margin-top:6px}.calls-detail-nav{margin-top:7px}.calls-detail-nav button{padding:6px 9px;font-size:10px}.calls-footnote{font-size:8px;margin-top:7px}}
@media(max-width:760px){.calls-sky .call-star[data-call-index="12"]{left:52%!important;top:83%!important}}
@media(max-width:360px) and (max-height:740px){.calls-slide{padding-top:53px;padding-bottom:68px}.calls-sky{min-height:165px}.calls-detail{padding:9px}.calls-detail h3{font-size:20px}.calls-detail blockquote{font-size:12px;line-height:1.28;margin:5px 0 4px}.calls-detail-note{font-size:9px;line-height:1.28}.calls-detail-author{font-size:9px;margin-top:4px}.calls-detail-nav{margin-top:5px}.calls-detail-nav button{padding:5px 8px;font-size:9px}.calls-footnote{font-size:7.5px;margin-top:5px}}
@media(max-height:760px) and (min-width:761px){.calls-sky{min-height:285px}.calls-board{gap:12px}.calls-detail blockquote{margin:10px 0 7px}}



/* Версия 8.6 — глава «Мне нужна улыбка»: пять случайных сюрпризов от Honda. */
.smile-slide .slide-inner{width:min(980px,100%)}
.smile-slide .section-head{margin-bottom:clamp(12px,2vh,20px)}
.smile-stage{position:relative;max-width:820px;margin:0 auto;padding:clamp(19px,3vw,34px);border:1px solid rgba(239,211,226,.95);border-radius:32px;background:radial-gradient(circle at 50% 0%,rgba(255,255,255,.98),transparent 54%),linear-gradient(145deg,#fff8fb 0%,#fff0f6 53%,#f2edfc 100%);box-shadow:0 20px 50px rgba(181,119,151,.14);text-align:center;overflow:hidden}
.smile-stage:before,.smile-stage:after{position:absolute;pointer-events:none;color:rgba(216,151,179,.26);font-family:Georgia,serif;line-height:1}
.smile-stage:before{content:'♡';top:-15px;right:19px;font-size:clamp(80px,11vw,132px);transform:rotate(12deg)}
.smile-stage:after{content:'✦';left:22px;bottom:15px;font-size:30px;color:rgba(180,158,218,.35)}
.smile-orbit{position:relative;display:grid;place-items:center;width:clamp(96px,13vw,132px);height:clamp(96px,13vw,132px);margin:0 auto 13px;border:1px solid rgba(235,195,216,.9);border-radius:50%;background:radial-gradient(circle at 35% 28%,#fff 0 15%,#ffe8f1 42%,#eee5fa 100%);box-shadow:0 12px 30px rgba(194,129,160,.17),inset 0 0 0 8px rgba(255,255,255,.46);font-size:clamp(43px,6vw,61px);animation:smileOrbit 4s ease-in-out infinite}
.smile-orbit:before,.smile-orbit:after{position:absolute;content:'✦';font-size:19px;color:#d7b4e7}.smile-orbit:before{top:3px;right:1px}.smile-orbit:after{left:1px;bottom:4px;color:#e5a9c5}
@keyframes smileOrbit{0%,100%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-5px) rotate(3deg)}}
.smile-stage h3{position:relative;margin:7px 0 8px;color:#a66b88;font:clamp(23px,3vw,32px)/1.15 Georgia,serif}
.smile-stage-copy{position:relative;max-width:590px;margin:0 auto;color:#967b8c;font-size:13px;line-height:1.55}
.smile-big-button{position:relative;display:inline-flex;align-items:center;justify-content:center;gap:11px;min-width:min(390px,100%);margin:20px auto 13px;padding:17px 27px;border:1px solid rgba(255,255,255,.8);border-radius:22px;background:linear-gradient(135deg,#eaa8c2,#d48aac 54%,#bca4dc);box-shadow:0 12px 27px rgba(188,119,154,.25),inset 0 1px 0 rgba(255,255,255,.65);color:#fff;font-size:clamp(15px,1.5vw,18px);font-weight:1000;letter-spacing:.01em;transition:transform .2s,box-shadow .2s}
.smile-big-button:hover{transform:translateY(-3px) scale(1.015);box-shadow:0 17px 34px rgba(188,119,154,.3)}
.smile-big-button:active{transform:scale(.97)}
.smile-big-button span{font-size:22px;filter:drop-shadow(0 2px 3px rgba(110,67,92,.18))}
.smile-types{position:relative;display:flex;justify-content:center;flex-wrap:wrap;gap:7px;margin:9px auto 0}
.smile-types span{display:inline-flex;align-items:center;gap:5px;padding:7px 10px;border:1px solid rgba(237,213,227,.95);border-radius:99px;background:rgba(255,255,255,.77);color:#a27f94;font-size:10px;font-weight:900}
.smile-saved-count{position:relative;margin-top:12px;color:#b18da2;font-size:10px;font-weight:900}
.smile-modal{position:fixed;z-index:720;inset:0;display:none;align-items:center;justify-content:center;padding:18px;background:rgba(61,43,63,.48);backdrop-filter:blur(8px)}
.smile-modal.open{display:flex;animation:appear .2s ease both}
.smile-note{position:relative;width:min(560px,100%);max-height:min(86vh,760px);overflow:auto;padding:28px 25px 22px;border:1px solid #efd0df;border-radius:28px;background:linear-gradient(145deg,#fffefa,#fff1f7 62%,#f2eefb);box-shadow:0 26px 75px rgba(78,48,76,.28);text-align:center}
.smile-note:before,.smile-note:after{position:absolute;pointer-events:none;color:rgba(219,157,187,.42);font-size:27px}.smile-note:before{content:'✦';top:14px;left:17px}.smile-note:after{content:'♡';right:18px;bottom:12px;font-family:Georgia,serif;font-size:25px}
.smile-close{position:absolute;z-index:2;right:12px;top:10px;width:34px;height:34px;border:1px solid #efd9e4;border-radius:50%;background:#fff;color:#ad7892;font-size:22px}
.smile-modal-stamp{font-size:35px;margin:2px 0 7px;filter:drop-shadow(0 4px 7px rgba(199,131,164,.18))}
.smile-modal-kicker{color:#bd86a0;font-size:9px;font-weight:1000;letter-spacing:.14em}
.smile-note h3{margin:8px 0 13px;color:#a46b87;font:clamp(23px,3vw,29px)/1.15 Georgia,serif}
.smile-modal-content{min-height:110px;display:grid;place-items:center;color:#865d75;font-size:15px;line-height:1.58}
.smile-message-copy{max-width:455px;margin:0 auto;padding:17px 18px;border:1px solid rgba(239,213,227,.9);border-radius:20px;background:rgba(255,255,255,.78);font:clamp(16px,2vw,20px)/1.48 Georgia,serif;color:#865d75}
.smile-message-author{display:block;margin-top:12px;color:#b17d98;font:900 10px/1.4 'Trebuchet MS',Arial,sans-serif;letter-spacing:.04em}
.smile-source{display:block;margin-top:9px;color:#b094a5;font-size:9px;font-weight:800}
.smile-photo{display:block;width:min(330px,100%);max-height:44vh;object-fit:contain;margin:0 auto 8px;padding:8px 8px 27px;border:1px solid #f0dce5;border-radius:5px;background:#fff;box-shadow:0 10px 24px rgba(145,99,124,.13);transform:rotate(-1deg)}
.smile-animation-scene{position:relative;width:min(390px,100%);height:185px;display:grid;place-items:center;overflow:hidden;border:1px solid #f0d8e6;border-radius:21px;background:radial-gradient(circle at 50% 55%,#fff 0,#fff2f8 55%,#f2effc 100%)}
.smile-animation-main{font-size:64px;animation:smileBounce 1.35s ease-in-out infinite}
.smile-animation-float{position:absolute;font-size:24px;animation:smileFloat 2.8s ease-in-out infinite}
.smile-animation-float:nth-child(2){left:14%;top:20%;animation-delay:-.4s}.smile-animation-float:nth-child(3){right:15%;top:17%;animation-delay:-1.1s}.smile-animation-float:nth-child(4){left:23%;bottom:16%;animation-delay:-1.8s}.smile-animation-float:nth-child(5){right:22%;bottom:13%;animation-delay:-.8s}
@keyframes smileBounce{0%,100%{transform:translateY(0) rotate(-5deg) scale(1)}50%{transform:translateY(-9px) rotate(5deg) scale(1.08)}}
@keyframes smileFloat{0%,100%{transform:translateY(4px) rotate(-8deg);opacity:.7}50%{transform:translateY(-10px) rotate(10deg);opacity:1}}
.smile-modal-actions{position:relative;display:flex;justify-content:center;flex-wrap:wrap;gap:8px;margin-top:18px}
.smile-modal-actions .btn{font-size:11px;padding:10px 14px}
.smile-modal-actions .btn.saved{background:#e8f3e7;color:#648a66;border-color:#cfe3cf}
@media(max-width:560px){.smile-slide{padding-top:58px;padding-bottom:76px}.smile-slide .section-head{margin-bottom:10px}.smile-slide .section-head h2{font-size:clamp(24px,6.6vw,32px)}.smile-stage{padding:15px 11px 13px;border-radius:22px}.smile-orbit{width:82px;height:82px;font-size:39px;margin-bottom:8px}.smile-stage h3{font-size:21px;margin:5px 0}.smile-stage-copy{font-size:10.5px;line-height:1.4}.smile-big-button{min-width:0;width:100%;margin:12px auto 8px;padding:13px 15px;border-radius:17px;font-size:14px}.smile-types{gap:5px}.smile-types span{font-size:8px;padding:6px 7px}.smile-saved-count{font-size:9px;margin-top:8px}.smile-note{padding:25px 14px 17px;border-radius:21px}.smile-modal-content{min-height:100px;font-size:13px}.smile-message-copy{padding:13px 12px;font-size:16px;line-height:1.42}.smile-photo{max-height:38vh;width:min(275px,100%)}.smile-animation-scene{height:160px}.smile-modal-actions{flex-direction:column;margin-top:12px}.smile-modal-actions .btn{width:100%}}
@media(max-width:360px) and (max-height:740px){.smile-slide{padding-top:52px;padding-bottom:68px}.smile-stage{padding:11px 9px}.smile-orbit{width:70px;height:70px;font-size:33px}.smile-stage h3{font-size:19px}.smile-stage-copy{font-size:9.5px}.smile-big-button{padding:10px;font-size:12px}.smile-types span{font-size:7.5px;padding:5px 6px}.smile-animation-scene{height:135px}}
@media(prefers-reduced-motion:reduce){.smile-orbit,.smile-animation-main,.smile-animation-float{animation:none!important}}


/* Версия 8.7 — генератор будущих приключений Honda × Связь. */
.adventure-slide .slide-inner{width:min(1120px,100%)}
.adventure-slide .section-head{margin-bottom:clamp(10px,1.8vh,18px)}
.adventure-wrap{display:grid;grid-template-columns:1.24fr .76fr;gap:14px;align-items:stretch}
.adventure-dream{position:relative;min-height:300px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;overflow:hidden;padding:clamp(20px,3vw,34px);border:1px solid rgba(238,201,220,.94);border-radius:30px;background:radial-gradient(circle at 50% 4%,rgba(255,255,255,.98),transparent 52%),linear-gradient(145deg,#fff5fa 0%,#fdebf4 56%,#eee9fb 100%);box-shadow:0 18px 43px rgba(181,119,151,.15)}
.adventure-dream:before,.adventure-dream:after{position:absolute;pointer-events:none;color:rgba(207,145,177,.28);font-family:Georgia,serif;line-height:1}
.adventure-dream:before{content:'✦';left:18px;top:15px;font-size:32px}
.adventure-dream:after{content:'♡';right:18px;bottom:2px;font-size:90px;transform:rotate(12deg)}
.adventure-ribbon{position:relative;z-index:1;display:inline-flex;align-items:center;gap:7px;margin-bottom:12px;padding:7px 12px;border:1px solid rgba(238,207,222,.95);border-radius:99px;background:rgba(255,255,255,.78);color:#b47b98;font-size:9px;font-weight:1000;letter-spacing:.13em}
.adventure-moon{position:relative;z-index:1;margin:0 0 7px;font-size:clamp(34px,4vw,48px);filter:drop-shadow(0 6px 12px rgba(169,143,194,.18));animation:adventureMoon 4s ease-in-out infinite}
@keyframes adventureMoon{0%,100%{transform:translateY(0) rotate(-5deg)}50%{transform:translateY(-5px) rotate(5deg)}}
.adventure-dream h3{position:relative;z-index:1;max-width:760px;margin:5px 0 12px;color:#a45f83;font:clamp(29px,3.8vw,46px)/1.12 Georgia,serif;letter-spacing:-.025em;text-wrap:balance;text-shadow:0 3px 16px rgba(220,154,183,.12)}
.adventure-dream p{position:relative;z-index:1;max-width:600px;margin:0 auto;color:#96798e;font-size:13px;line-height:1.55}
.adventure-signature{position:relative;z-index:1;margin-top:13px;color:#b486a0;font-size:10px;font-weight:900;letter-spacing:.05em}
.adventure-side{display:flex;flex-direction:column;gap:12px}
.adventure-card{position:relative;flex:1;display:flex;flex-direction:column;justify-content:center;gap:8px;min-height:130px;padding:18px 19px;border:1px solid rgba(237,213,228,.96);border-radius:23px;background:linear-gradient(145deg,rgba(255,255,255,.95),rgba(255,243,249,.93));box-shadow:0 10px 24px rgba(178,119,150,.09);text-align:left;overflow:hidden}
.adventure-card:nth-child(2){background:linear-gradient(145deg,rgba(255,255,255,.96),rgba(242,238,252,.96))}
.adventure-card:after{content:'♡';position:absolute;right:13px;top:7px;color:rgba(211,151,179,.35);font:32px Georgia,serif}
.adventure-card-icon{font-size:27px;line-height:1}
.adventure-card h4{margin:0;color:#a66d89;font-size:clamp(15px,1.45vw,18px);line-height:1.3}
.adventure-card p{margin:0;color:#a58b9b;font-size:11px;line-height:1.45}
.adventure-actions{display:flex;justify-content:center;align-items:center;gap:9px;flex-wrap:wrap;margin:15px auto 0}
.adventure-draw{display:inline-flex;align-items:center;justify-content:center;gap:9px;min-height:48px;padding:12px 22px;border:1px solid rgba(255,255,255,.8);border-radius:17px;background:linear-gradient(135deg,#eaa8c2,#d48aac 54%,#bca4dc);box-shadow:0 11px 24px rgba(188,119,154,.22),inset 0 1px 0 rgba(255,255,255,.7);color:white;font-size:13px;font-weight:1000;transition:transform .2s,box-shadow .2s}
.adventure-draw:hover{transform:translateY(-3px);box-shadow:0 16px 31px rgba(188,119,154,.28)}
.adventure-draw:active{transform:scale(.97)}
.adventure-saved{color:#b18da2;font-size:10px;font-weight:900}
.adventure-ticket{display:none;max-width:820px;margin:12px auto 0;padding:13px 17px;border:1px dashed #e2b5cb;border-radius:18px;background:rgba(255,255,255,.78);text-align:center;animation:appear .24s ease both}
.adventure-ticket.open{display:block;position:fixed;z-index:650;left:50%;top:50%;transform:translate(-50%,-50%);width:min(620px,calc(100vw - 30px));max-height:min(78vh,650px);overflow:auto;padding:23px 20px;border:1px solid #e8c1d4;border-radius:26px;background:linear-gradient(145deg,#fffefa,#fff1f7 62%,#f2eefb);box-shadow:0 0 0 100vmax rgba(59,42,62,.5),0 26px 75px rgba(78,48,76,.28);animation:adventureTicketFade .22s ease both}
.adventure-ticket-label{color:#bd86a0;font-size:8.5px;font-weight:1000;letter-spacing:.14em}
.adventure-ticket h4{margin:6px 0;color:#a36483;font:clamp(17px,2vw,22px)/1.25 Georgia,serif}
.adventure-ticket p{margin:0;color:#9d8293;font-size:10px;line-height:1.4}
.adventure-ticket-actions{display:flex;justify-content:center;gap:7px;flex-wrap:wrap;margin-top:9px}
.adventure-ticket-actions .btn{font-size:9px;padding:7px 10px}
.adventure-ticket-close{position:absolute;right:11px;top:10px;width:32px;height:32px;border:1px solid #efd9e4;border-radius:50%;background:#fff;color:#ad7892;font-size:20px}
.adventure-ticket.open .adventure-ticket-icon{font-size:28px;margin-top:8px}
@keyframes adventureTicketFade{from{opacity:0}to{opacity:1}}
@media(max-width:850px){.adventure-wrap{grid-template-columns:1fr;gap:9px}.adventure-dream{min-height:250px}.adventure-side{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px}.adventure-card{min-height:120px;padding:13px}.adventure-card h4{font-size:14px}}
@media(max-width:560px){
 .adventure-slide{padding-top:55px;padding-bottom:72px}
 .adventure-slide .section-head{margin-bottom:9px}
 .adventure-slide .section-head h2{font-size:clamp(24px,6.3vw,31px)}
 .adventure-slide .section-head p{font-size:10.5px;line-height:1.35}
 .adventure-wrap{gap:7px}
 .adventure-dream{min-height:205px;padding:14px 11px;border-radius:21px}
 .adventure-dream:before{left:10px;top:8px;font-size:22px}
 .adventure-dream:after{right:7px;bottom:-6px;font-size:60px}
 .adventure-ribbon{font-size:7.5px;padding:5px 8px;margin-bottom:6px}
 .adventure-moon{font-size:31px;margin-bottom:3px}
 .adventure-dream h3{font-size:clamp(23px,6.5vw,29px);line-height:1.13;margin:3px 0 7px}
 .adventure-dream p{font-size:10px;line-height:1.35}
 .adventure-signature{font-size:8px;margin-top:8px}
 .adventure-side{gap:6px}
 .adventure-card{min-height:103px;padding:9px 9px 8px;border-radius:15px;gap:5px}
 .adventure-card-icon{font-size:20px}
 .adventure-card h4{font-size:10.5px;line-height:1.25}
 .adventure-card p{font-size:8.5px;line-height:1.25}
 .adventure-actions{margin-top:8px;gap:6px}
 .adventure-draw{width:100%;min-height:42px;padding:10px 13px;border-radius:14px;font-size:11px}
 .adventure-saved{font-size:8.5px}
 .adventure-ticket{margin-top:7px;padding:9px 10px;border-radius:14px}
 .adventure-ticket.open{padding:22px 13px 15px;border-radius:21px;max-height:76vh}
 .adventure-ticket-close{right:8px;top:7px;width:30px;height:30px}
 .adventure-ticket-label{font-size:7px}
 .adventure-ticket h4{font-size:16px;margin:4px 0}
 .adventure-ticket p{font-size:8.5px}
 .adventure-ticket-actions{margin-top:7px}
 .adventure-ticket-actions .btn{font-size:8px;padding:6px 8px}
}
@media(max-width:360px) and (max-height:740px){.adventure-slide{padding-top:49px;padding-bottom:65px}.adventure-dream{min-height:185px;padding:11px 9px}.adventure-dream h3{font-size:22px}.adventure-card{min-height:95px}.adventure-card h4{font-size:9.5px}}
@media(prefers-reduced-motion:reduce){.adventure-moon{animation:none!important}}


/* Версия 8.8 — десять индивидуальных оформлений для выбранных глав переписки.
   Меняется только визуальная подача; настоящие сообщения, даты и кнопки остаются прежними. */
#slide-quote-1,#slide-quote-2,#slide-quote-3,#slide-quote-4,#slide-quote-5,
#slide-quote-6,#slide-quote-7,#slide-quote-8,#slide-quote-9,#slide-quote-10{isolation:isolate}
#slide-quote-1 .quote-topline,#slide-quote-2 .quote-topline,#slide-quote-3 .quote-topline,
#slide-quote-4 .quote-topline,#slide-quote-5 .quote-topline,#slide-quote-6 .quote-topline,
#slide-quote-7 .quote-topline,#slide-quote-8 .quote-topline,#slide-quote-9 .quote-topline,
#slide-quote-10 .quote-topline{padding-bottom:10px;border-bottom:1px solid rgba(220,178,199,.52)}
#slide-quote-1 .quote-slide .chat-card,#slide-quote-2 .chat-card,#slide-quote-3 .chat-card,
#slide-quote-4 .chat-card,#slide-quote-5 .chat-card,#slide-quote-6 .chat-card,
#slide-quote-7 .chat-card,#slide-quote-8 .chat-card,#slide-quote-9 .chat-card,
#slide-quote-10 .chat-card{transition:transform .24s ease,box-shadow .24s ease,border-color .24s ease}
#slide-quote-1 .chat-card:hover,#slide-quote-2 .chat-card:hover,#slide-quote-3 .chat-card:hover,
#slide-quote-4 .chat-card:hover,#slide-quote-5 .chat-card:hover,#slide-quote-6 .chat-card:hover,
#slide-quote-7 .chat-card:hover,#slide-quote-8 .chat-card:hover,#slide-quote-9 .chat-card:hover,
#slide-quote-10 .chat-card:hover{transform:translateY(-4px);box-shadow:0 18px 34px rgba(100,65,112,.16)}

/* 11 — Тёплые слова: большая цитата-письмо и аккуратные ответы вокруг неё. */
#slide-quote-1{background:radial-gradient(circle at 8% 12%,rgba(255,218,231,.9),transparent 30%),radial-gradient(circle at 92% 84%,rgba(238,224,250,.9),transparent 32%),linear-gradient(145deg,#fffaf7,#fff1f6 56%,#f8f2fc)}
#slide-quote-1 .slide-inner{width:min(1320px,100%);padding:22px 26px 20px;border:1px solid #efd0df;border-radius:32px;background:linear-gradient(135deg,rgba(255,255,255,.92),rgba(255,247,250,.86));box-shadow:0 24px 60px rgba(184,115,148,.17)}
#slide-quote-1 .quote-topline{border-bottom-color:#efd5e1}
#slide-quote-1 .section-head h2{font-size:clamp(34px,4vw,48px);letter-spacing:-.035em}
#slide-quote-1 .section-head h2:before{content:'✉ ';color:#d795b3;font-size:.74em}
#slide-quote-1 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:13px}
#slide-quote-1 .chat-card{min-height:145px;border-radius:20px 20px 20px 7px;background:linear-gradient(150deg,#fff,#fff1f6);border-color:#edc9da;box-shadow:0 10px 24px rgba(177,111,143,.11)}
#slide-quote-1 .chat-card:nth-child(1){grid-column:span 2;min-height:158px;background:linear-gradient(135deg,#fff 0%,#ffeaf2 100%);border:1.5px solid #e6b6cc}
#slide-quote-1 .chat-card:nth-child(1) .chat-text{font-size:clamp(19px,1.8vw,25px);line-height:1.38;color:#80566d}
#slide-quote-1 .chat-card:nth-child(5){background:linear-gradient(145deg,#fff9fc,#f4effb)}
#slide-quote-1 .chat-card:before{content:'ПИСЬМО';position:absolute;left:15px;bottom:10px;color:#c18ba4;font-size:7px;letter-spacing:.13em;font-weight:900;opacity:.72}
#slide-quote-1 .chat-card-foot{position:relative;z-index:1}
#slide-quote-1 .quote-bottomline{border:1px solid #f0d7e3;background:#fff7fa}

/* 13 — О чём хочется помнить: scrapbook-коллаж с мягким наклоном карточек. */
#slide-quote-2{background:radial-gradient(circle at 90% 10%,#e6def6 0,transparent 30%),radial-gradient(circle at 10% 90%,#ffe3ed 0,transparent 30%),linear-gradient(140deg,#fbf8ff,#f7f1fb 55%,#fff5f8)}
#slide-quote-2 .slide-inner{width:min(1300px,100%);padding:21px 24px 18px;border:1px solid #e6d9ee;border-radius:27px;background:rgba(255,255,255,.74);box-shadow:0 22px 54px rgba(126,99,151,.15)}
#slide-quote-2 .quote-topline{border-bottom:1px dashed #d9c9e8}
#slide-quote-2 .quote-chapter-tag{background:#eee7f8;color:#856d9b;border-radius:8px 15px 8px 15px}
#slide-quote-2 .section-head h2{font-size:clamp(32px,3.8vw,45px);color:#7d638f}
#slide-quote-2 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
#slide-quote-2 .chat-card{min-height:140px;padding:17px 17px 14px;border:1px solid #e6d9ee;border-radius:6px 19px 8px 19px;background:linear-gradient(155deg,#fff,#f8f3fc);box-shadow:0 11px 22px rgba(121,98,145,.12)}
#slide-quote-2 .chat-card:nth-child(odd){transform:rotate(-.65deg)}
#slide-quote-2 .chat-card:nth-child(even){transform:rotate(.7deg);background:linear-gradient(155deg,#fff,#fff3f8)}
#slide-quote-2 .chat-card:before{content:'';position:absolute;top:-2px;left:36%;width:64px;height:13px;border-radius:0 0 5px 5px;background:rgba(213,190,228,.55);transform:rotate(-3deg)}
#slide-quote-2 .chat-card:nth-child(even):before{background:rgba(242,195,214,.55);transform:rotate(3deg)}
#slide-quote-2 .chat-card:hover{transform:translateY(-5px) rotate(0)!important}
#slide-quote-2 .quote-bottomline{background:#f0eafa;border:1px dashed #d9c8e8}

/* 14 — Ночные пожелания: отдельная сцена под ночным небом. */
#slide-quote-3{background:radial-gradient(circle at 78% 12%,rgba(132,113,179,.34),transparent 24%),radial-gradient(circle at 15% 80%,rgba(82,91,145,.3),transparent 28%),linear-gradient(145deg,#25243e 0%,#393254 52%,#282944 100%);color:#f7edf8}
#slide-quote-3:before{content:'☾';z-index:0;top:7%;left:7%;font-size:clamp(56px,8vw,105px);color:#f4e7bd;opacity:.72;filter:drop-shadow(0 0 24px rgba(255,239,188,.42))}
#slide-quote-3:after{content:'✦  ·  ✧  ·  ✦';z-index:0;right:5%;bottom:13%;font-size:clamp(18px,2.4vw,30px);letter-spacing:.5em;color:#e5d7ff;opacity:.65}
#slide-quote-3 .slide-inner{width:min(1290px,100%);padding:22px 25px 19px;border:1px solid rgba(222,207,255,.26);border-radius:30px;background:rgba(35,33,61,.78);box-shadow:0 25px 65px rgba(8,8,25,.35);backdrop-filter:blur(14px)}
#slide-quote-3 .quote-topline{border-color:rgba(222,207,255,.23)}
#slide-quote-3 .quote-chapter-tag{background:rgba(222,208,255,.12);color:#e1d3f8}
#slide-quote-3 .quote-count{background:rgba(255,255,255,.09);color:#cdbfe8}
#slide-quote-3 .section-head h2{color:#fff0d4;font-size:clamp(34px,4vw,48px);text-shadow:0 0 24px rgba(220,198,255,.22)}
#slide-quote-3 .section-head p{color:#d4c9e9}
#slide-quote-3 .section-kicker{background:rgba(213,196,255,.12);border-color:rgba(228,211,255,.22);color:#e6d8ff}
#slide-quote-3 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
#slide-quote-3 .chat-card{min-height:135px;padding:14px 16px 12px;border:1px solid rgba(222,208,255,.58);border-radius:17px;background:linear-gradient(145deg,rgba(255,255,255,.97),rgba(242,236,255,.94));box-shadow:0 9px 24px rgba(8,8,25,.2)}
#slide-quote-3 .chat-card.from-honda{border-left:4px solid #d59bb9}
#slide-quote-3 .chat-card.from-svyaz{border-left:4px solid #a99bd4;background:linear-gradient(145deg,#fff,rgba(238,235,255,.97))}
#slide-quote-3 .chat-text{color:#554b70}
#slide-quote-3 .quote-bottomline{background:rgba(232,220,255,.12);border:1px solid rgba(224,211,255,.22);color:#e2d6f1}
#slide-quote-3 .quote-bottomline .btn{background:linear-gradient(135deg,#f3d9eb,#dcd4f7);color:#594a70}

/* 16 — Ещё немного нежности: открытки на рассвете. */
#slide-quote-4{background:radial-gradient(ellipse at 50% 100%,#ffe7c9 0,transparent 45%),radial-gradient(circle at 8% 15%,#ffe0e4 0,transparent 29%),linear-gradient(145deg,#fffaf2,#fff1e9 56%,#fff5f8)}
#slide-quote-4 .slide-inner{width:min(1300px,100%);padding:22px 25px 18px;border:1px solid #f0d7c8;border-radius:34px;background:rgba(255,255,255,.7);box-shadow:0 22px 55px rgba(198,133,109,.14)}
#slide-quote-4 .section-head h2{color:#a76f71;font-size:clamp(32px,3.7vw,44px)}
#slide-quote-4 .section-kicker{background:#fff0e8;color:#b8797a;border-color:#f1d8ce}
#slide-quote-4 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
#slide-quote-4 .chat-card{min-height:128px;border-radius:18px 18px 18px 5px;border:1px solid #efd7cc;background:linear-gradient(145deg,#fff,#fff7ed);box-shadow:0 9px 22px rgba(177,126,104,.11)}
#slide-quote-4 .chat-card:nth-child(1),#slide-quote-4 .chat-card:nth-child(4){background:linear-gradient(145deg,#fff,#fff0ea)}
#slide-quote-4 .chat-card:nth-child(2),#slide-quote-4 .chat-card:nth-child(5){background:linear-gradient(145deg,#fff,#fff6e8)}
#slide-quote-4 .chat-card:before{content:'☀';position:absolute;right:13px;top:12px;color:#e0ad80;font-size:17px;opacity:.66}
#slide-quote-4 .chat-card:after{content:''}
#slide-quote-4 .quote-bottomline{background:#fff1e9;border:1px solid #efd8cc;color:#a87d73}

/* 17 — Фирменная связь: каждая реплика как отдельный сигнал. */
#slide-quote-5{background:radial-gradient(circle at 90% 15%,#dcefe5 0,transparent 29%),radial-gradient(circle at 10% 85%,#e5e3f6 0,transparent 29%),linear-gradient(145deg,#fbfff9,#eff8f1 57%,#f5f1fb)}
#slide-quote-5 .slide-inner{width:min(1300px,100%);padding:22px 25px 18px;border:1px solid #d7e8da;border-radius:29px;background:rgba(255,255,255,.75);box-shadow:0 22px 52px rgba(94,138,111,.13)}
#slide-quote-5 .section-head h2{color:#668373;font-size:clamp(33px,3.8vw,45px)}
#slide-quote-5 .quote-chapter-tag{background:#e8f4eb;color:#718d79}
#slide-quote-5 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
#slide-quote-5 .chat-card{min-height:126px;border-radius:17px;border:1px solid #d7e7da;background:linear-gradient(145deg,#fff,#f2faf3);box-shadow:0 9px 21px rgba(92,137,108,.1)}
#slide-quote-5 .chat-card.from-honda{border-left:5px solid #d9a1bd}
#slide-quote-5 .chat-card.from-svyaz{border-right:5px solid #9db5a4;background:linear-gradient(145deg,#fff,#edf6f1)}
#slide-quote-5 .chat-grid{counter-reset:signal}
#slide-quote-5 .chat-card:before{counter-increment:signal;content:'СИГНАЛ 0' counter(signal);display:inline-block;position:absolute;top:10px;right:39px;color:#86a08e;font-size:7px;letter-spacing:.12em;font-weight:900}
#slide-quote-5 .chat-card:after{content:'〰';right:13px;top:7px;color:#91b19a;font-size:18px}
#slide-quote-5 .quote-bottomline{background:#eaf4ec;border:1px solid #d8e8dc;color:#708c7a}

/* 18 — Связь-связь и ещё связь: визуальный пинг-понг реплик. */
#slide-quote-6{background:radial-gradient(circle at 8% 15%,#dcedf3 0,transparent 30%),radial-gradient(circle at 92% 85%,#f2e0f1 0,transparent 31%),linear-gradient(145deg,#f8fdff,#eff6fa 58%,#faf1f8)}
#slide-quote-6 .slide-inner{width:min(1160px,100%);padding:22px 27px 19px;border:1px solid #d6e5ec;border-radius:32px;background:rgba(255,255,255,.76);box-shadow:0 22px 55px rgba(98,132,151,.14)}
#slide-quote-6 .section-head h2{color:#648393;font-size:clamp(32px,3.6vw,43px)}
#slide-quote-6 .chat-grid{display:flex;flex-direction:column;gap:10px;max-width:950px;margin:0 auto;position:relative;padding:4px 0}
#slide-quote-6 .chat-grid:before{content:'';position:absolute;left:50%;top:0;bottom:0;width:2px;background:repeating-linear-gradient(to bottom,#b8cfda 0 7px,transparent 7px 14px);opacity:.75}
#slide-quote-6 .chat-card{width:78%;min-height:86px;padding:12px 16px 10px;border:1px solid #d7e5ed;border-radius:20px;background:linear-gradient(145deg,#fff,#eef7fb);box-shadow:0 8px 20px rgba(91,126,147,.1);z-index:1}
#slide-quote-6 .chat-card.from-honda{align-self:flex-end;border-right:4px solid #d59ab9;border-top-left-radius:20px}
#slide-quote-6 .chat-card.from-svyaz{align-self:flex-start;border-left:4px solid #9d9ac8;border-top-right-radius:20px;background:linear-gradient(145deg,#fff,#f4effb)}
#slide-quote-6 .chat-card:before{content:'↔';position:absolute;top:calc(50% - 11px);font-size:16px;color:#91a9bc;opacity:.72}
#slide-quote-6 .chat-card.from-honda:before{left:-29px}
#slide-quote-6 .chat-card.from-svyaz:before{right:-29px}
#slide-quote-6 .chat-card:after{content:'🤙';opacity:.42}
#slide-quote-6 .quote-bottomline{background:#edf5f9;border:1px solid #dbe8ed;color:#6e8e9d}

/* 20 — Милоты в ленту: карточки как аккуратные публикации. */
#slide-quote-7{background:radial-gradient(circle at 10% 10%,#ffe8d9 0,transparent 30%),radial-gradient(circle at 92% 90%,#eadff5 0,transparent 30%),linear-gradient(145deg,#fffaf5,#fff4e9 55%,#f8f2fb)}
#slide-quote-7 .slide-inner{width:min(1300px,100%);padding:22px 25px 18px;border:1px solid #f0dece;border-radius:28px;background:rgba(255,255,255,.76);box-shadow:0 22px 55px rgba(176,126,94,.14)}
#slide-quote-7 .section-head h2{color:#a8735e;font-size:clamp(34px,3.8vw,46px)}
#slide-quote-7 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:13px}
#slide-quote-7 .chat-card{min-height:132px;padding:16px 17px 13px;border-radius:18px;border:1px solid #edddce;background:linear-gradient(150deg,#fff,#fff5e9);box-shadow:0 9px 23px rgba(160,115,88,.12)}
#slide-quote-7 .chat-card:nth-child(2),#slide-quote-7 .chat-card:nth-child(5){background:linear-gradient(150deg,#fff,#f7effa);border-color:#e7d9e9}
#slide-quote-7 .chat-card:before{content:'♡  В ЛЕНТЕ';position:absolute;right:13px;bottom:8px;color:#c18d78;font-size:7px;font-weight:900;letter-spacing:.12em}
#slide-quote-7 .chat-card-foot{padding-right:70px}
#slide-quote-7 .chat-card:after{content:'▶';top:11px;right:12px;width:25px;height:25px;display:grid;place-items:center;border-radius:50%;background:#ffe5d4;color:#bd836e;font-size:9px;opacity:.9}
#slide-quote-7 .quote-bottomline{background:#fff0e5;border:1px solid #f0dccd;color:#a77b68}

/* 21 — Ваши маленькие приколы: комиксные панели и реплики-баблы. */
#slide-quote-8{background:radial-gradient(circle at 88% 12%,#e9ddfa 0,transparent 30%),radial-gradient(circle at 12% 88%,#ffe3ef 0,transparent 31%),linear-gradient(145deg,#fbf8ff,#f4effb 56%,#fff3f8)}
#slide-quote-8 .slide-inner{width:min(1310px,100%);padding:22px 25px 18px;border:2px solid #e5d8ef;border-radius:25px;background:rgba(255,255,255,.83);box-shadow:0 19px 48px rgba(131,105,159,.14)}
#slide-quote-8 .section-head h2{color:#80668f;font-size:clamp(34px,3.8vw,46px)}
#slide-quote-8 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
#slide-quote-8 .chat-card{min-height:137px;border:2px solid #dcd0eb;border-radius:19px 19px 19px 5px;background:linear-gradient(145deg,#fff,#f6f0fc);box-shadow:4px 5px 0 rgba(183,160,204,.18)}
#slide-quote-8 .chat-card:nth-child(even){border-color:#efcfdd;border-radius:19px 19px 5px 19px;background:linear-gradient(145deg,#fff,#fff0f6);box-shadow:4px 5px 0 rgba(223,169,193,.2)}
#slide-quote-8 .chat-card:before{content:'ХА!';position:absolute;top:8px;right:13px;color:#9e86b4;font-family:Georgia,serif;font-weight:900;font-size:10px;letter-spacing:.08em;transform:rotate(8deg)}
#slide-quote-8 .chat-card:nth-child(even):before{content:'АХАХ';color:#c181a0;transform:rotate(-7deg)}
#slide-quote-8 .chat-card:after{content:'✦';right:13px;bottom:8px;top:auto;color:#d4a0bc;opacity:.8}
#slide-quote-8 .quote-bottomline{background:#f2ecfa;border:2px dashed #dfd1ed;color:#866d9b}

/* 22 — Когда хочется поболтать: мини-журнал звонков. */
#slide-quote-9{background:radial-gradient(circle at 10% 15%,#dceef4 0,transparent 29%),radial-gradient(circle at 90% 82%,#f1e2f1 0,transparent 32%),linear-gradient(145deg,#f9fdff,#eef7fa 55%,#faf1f8)}
#slide-quote-9 .slide-inner{width:min(1360px,100%);padding:22px 24px 17px;border:1px solid #d5e6ed;border-radius:30px;background:rgba(255,255,255,.78);box-shadow:0 22px 55px rgba(98,139,157,.15)}
#slide-quote-9 .section-head h2{color:#648393;font-size:clamp(33px,3.8vw,46px)}
#slide-quote-9 .quote-count{background:#e8f3f7;color:#6e8f9e}
#slide-quote-9 .chat-grid{grid-template-columns:repeat(4,minmax(0,1fr));gap:11px}
#slide-quote-9 .chat-card{min-height:130px;padding:15px 14px 11px;border:1px solid #d4e5ec;border-radius:17px;background:linear-gradient(145deg,#fff,#f0f8fb);box-shadow:0 9px 22px rgba(91,132,151,.11)}
#slide-quote-9 .chat-card.from-svyaz{background:linear-gradient(145deg,#fff,#f7eff9);border-color:#e8d9ec}
#slide-quote-9 .chat-card:before{content:'☎';position:absolute;right:12px;bottom:8px;font-size:23px;color:#91b4c3;opacity:.22}
#slide-quote-9 .chat-card:after{content:'НА СВЯЗИ';top:auto;bottom:11px;right:42px;font-size:7px;letter-spacing:.12em;opacity:.7;color:#78a0b0}
#slide-quote-9 .chat-card-foot{padding-right:55px}
#slide-quote-9 .quote-bottomline{background:#eaf4f8;border:1px solid #d6e7ed;color:#6b8998}

/* 24 — Маленькие знаки внимания: коллекция тёплых открыток. */
#slide-quote-10{background:radial-gradient(circle at 10% 12%,#ffe6ee 0,transparent 30%),radial-gradient(circle at 90% 88%,#e9e1f7 0,transparent 31%),linear-gradient(145deg,#fffaf8,#fff2f6 55%,#f4effa)}
#slide-quote-10 .slide-inner{width:min(1320px,100%);padding:22px 25px 18px;border:1px solid #efd4e1;border-radius:32px;background:rgba(255,255,255,.76);box-shadow:0 23px 57px rgba(180,113,149,.14)}
#slide-quote-10 .section-head h2{color:#9c5e78;font-size:clamp(33px,3.7vw,45px)}
#slide-quote-10 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
#slide-quote-10 .chat-card{min-height:128px;padding:17px 17px 13px;border:1px solid #ead4df;border-radius:5px 18px 5px 18px;background:linear-gradient(145deg,#fff,#fff7ed);box-shadow:0 10px 22px rgba(169,120,139,.11)}
#slide-quote-10 .chat-card:nth-child(3n+2){background:linear-gradient(145deg,#fff,#f5f0fb);border-color:#e2d8ec}
#slide-quote-10 .chat-card:nth-child(3n){background:linear-gradient(145deg,#fff,#fff0f5)}
#slide-quote-10 .chat-card:before{content:'✉';position:absolute;top:7px;right:12px;color:#d59bb5;font-size:17px;opacity:.65}
#slide-quote-10 .chat-card:after{content:'СОХРАНИТЬ';top:auto;right:12px;bottom:10px;font-size:6.5px;letter-spacing:.13em;color:#bd8da4;opacity:.72}
#slide-quote-10 .chat-card-foot{padding-right:70px}
#slide-quote-10 .quote-bottomline{background:#fff0f5;border:1px dashed #e9cbd9;color:#9c6e83}

/* Универсальная адаптация новых композиций: не уменьшаем текст и не выпускаем декор за край. */
@media(max-width:1100px) and (min-width:761px){
 #slide-quote-9 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr))}
 #slide-quote-6 .chat-card{width:82%}
 #slide-quote-1 .chat-card:first-child{grid-column:span 2}
}
@media(max-width:760px){
 #slide-quote-1 .slide-inner,#slide-quote-2 .slide-inner,#slide-quote-3 .slide-inner,
 #slide-quote-4 .slide-inner,#slide-quote-5 .slide-inner,#slide-quote-6 .slide-inner,
 #slide-quote-7 .slide-inner,#slide-quote-8 .slide-inner,#slide-quote-9 .slide-inner,
 #slide-quote-10 .slide-inner{padding:13px 12px 11px;border-radius:22px}
 #slide-quote-1 .section-head h2,#slide-quote-2 .section-head h2,#slide-quote-3 .section-head h2,
 #slide-quote-4 .section-head h2,#slide-quote-5 .section-head h2,#slide-quote-6 .section-head h2,
 #slide-quote-7 .section-head h2,#slide-quote-8 .section-head h2,#slide-quote-9 .section-head h2,
 #slide-quote-10 .section-head h2{font-size:clamp(25px,6.1vw,34px);line-height:1.1}
 #slide-quote-1 .chat-grid,#slide-quote-2 .chat-grid,#slide-quote-3 .chat-grid,
 #slide-quote-4 .chat-grid,#slide-quote-5 .chat-grid,#slide-quote-7 .chat-grid,
 #slide-quote-8 .chat-grid,#slide-quote-9 .chat-grid,#slide-quote-10 .chat-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
 #slide-quote-1 .chat-card,#slide-quote-2 .chat-card,#slide-quote-3 .chat-card,
 #slide-quote-4 .chat-card,#slide-quote-5 .chat-card,#slide-quote-7 .chat-card,
 #slide-quote-8 .chat-card,#slide-quote-9 .chat-card,#slide-quote-10 .chat-card{min-height:118px;padding:10px 10px 8px;border-radius:14px;transform:none}
 #slide-quote-1 .chat-card:first-child{grid-column:span 2;min-height:130px}
 #slide-quote-1 .chat-card:first-child .chat-text{font-size:17px;line-height:1.35}
 #slide-quote-1 .chat-card:before,#slide-quote-2 .chat-card:before,#slide-quote-4 .chat-card:before,
 #slide-quote-5 .chat-card:before,#slide-quote-7 .chat-card:before,#slide-quote-8 .chat-card:before,
 #slide-quote-9 .chat-card:before,#slide-quote-10 .chat-card:before{font-size:7px}
 #slide-quote-2 .chat-card:nth-child(odd),#slide-quote-2 .chat-card:nth-child(even){transform:none}
 #slide-quote-3 .slide-inner{background:rgba(35,33,61,.86)}
 #slide-quote-3 .chat-card{min-height:118px}
 #slide-quote-4 .chat-card:before{font-size:13px}
 #slide-quote-5 .chat-card:before{right:25px;top:7px}
 #slide-quote-6 .chat-grid{max-width:100%;gap:8px}
 #slide-quote-6 .chat-grid:before{left:50%}
 #slide-quote-6 .chat-card{width:88%;min-height:82px;padding:9px 11px}
 #slide-quote-6 .chat-card.from-honda{align-self:flex-end}
 #slide-quote-6 .chat-card.from-svyaz{align-self:flex-start}
 #slide-quote-6 .chat-card.from-honda:before{left:-20px}
 #slide-quote-6 .chat-card.from-svyaz:before{right:-20px}
 #slide-quote-7 .chat-card:after{width:21px;height:21px;font-size:8px}
 #slide-quote-8 .chat-card{border-width:1.5px;box-shadow:2px 3px 0 rgba(183,160,204,.17)}
 #slide-quote-9 .chat-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
 #slide-quote-9 .chat-card:before{font-size:17px}
 #slide-quote-9 .chat-card:after{font-size:6px;right:32px}
 #slide-quote-10 .chat-card{border-radius:5px 14px 5px 14px}
}
@media(max-width:420px){
 #slide-quote-1 .chat-grid,#slide-quote-2 .chat-grid,#slide-quote-3 .chat-grid,
 #slide-quote-4 .chat-grid,#slide-quote-5 .chat-grid,#slide-quote-7 .chat-grid,
 #slide-quote-8 .chat-grid,#slide-quote-9 .chat-grid,#slide-quote-10 .chat-grid{grid-template-columns:1fr}
 #slide-quote-1 .chat-card:first-child{grid-column:auto}
 #slide-quote-1 .chat-card,#slide-quote-2 .chat-card,#slide-quote-3 .chat-card,
 #slide-quote-4 .chat-card,#slide-quote-5 .chat-card,#slide-quote-7 .chat-card,
 #slide-quote-8 .chat-card,#slide-quote-9 .chat-card,#slide-quote-10 .chat-card{min-height:0}
 #slide-quote-6 .chat-card{width:92%}
}
@media(prefers-reduced-motion:reduce){
 #slide-quote-1 .chat-card,#slide-quote-2 .chat-card,#slide-quote-3 .chat-card,
 #slide-quote-4 .chat-card,#slide-quote-5 .chat-card,#slide-quote-6 .chat-card,
 #slide-quote-7 .chat-card,#slide-quote-8 .chat-card,#slide-quote-9 .chat-card,
 #slide-quote-10 .chat-card{transition:none}
}



/* Финальная подгонка главы «Связь-связь»: компактная сетка на широком экране и свайп-лента на телефоне. */
#slide-quote-6 .chat-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:13px 22px;max-width:980px;margin:0 auto;position:relative;padding:4px 0}
#slide-quote-6 .chat-grid:before{content:'';position:absolute;left:50%;top:10%;bottom:10%;width:2px;background:repeating-linear-gradient(to bottom,#b8cfda 0 7px,transparent 7px 14px);opacity:.75}
#slide-quote-6 .chat-card{width:94%;min-height:124px;align-self:stretch;justify-self:stretch}
#slide-quote-6 .chat-card:nth-child(odd){justify-self:end}
#slide-quote-6 .chat-card:nth-child(even){justify-self:start}
#slide-quote-6 .chat-card.from-honda:before{left:-23px}
#slide-quote-6 .chat-card.from-svyaz:before{right:-23px}
@media(max-width:760px){
 #slide-quote-6 .chat-grid{display:flex;flex-direction:row;gap:9px;max-width:none;overflow-x:auto;overflow-y:hidden;padding:5px 4px 12px;scroll-snap-type:x mandatory;scrollbar-width:thin;scrollbar-color:#b8cfda transparent;overscroll-behavior-x:contain}
 #slide-quote-6 .chat-grid:before{display:none}
 #slide-quote-6 .chat-card{flex:0 0 84%;width:84%;min-height:132px;align-self:stretch;justify-self:auto;scroll-snap-align:start}
 #slide-quote-6 .chat-card.from-honda:before{left:auto;right:-20px}
 #slide-quote-6 .chat-card.from-svyaz:before{right:-20px}
}



/* Полировка: декоративные метки не должны попадать на даты, подписи или кнопки. */
#slide-quote-1 .chat-card:before{content:none}
#slide-quote-4 .chat-card:before{content:none}
#slide-quote-5 .chat-card:before{top:42%;right:7px;left:auto;writing-mode:vertical-rl;transform:translateY(-50%);padding:4px 2px;border-radius:6px;background:rgba(226,240,229,.72);font-size:6px;letter-spacing:.08em}
#slide-quote-7 .chat-card:before{content:none}
#slide-quote-10 .chat-card:before,#slide-quote-10 .chat-card:after{content:none}
#slide-quote-10 .chat-card{background-image:repeating-linear-gradient(to bottom,transparent 0 27px,rgba(218,194,207,.12) 27px 28px);box-shadow:inset 0 0 0 4px rgba(255,255,255,.62),0 10px 22px rgba(169,120,139,.11)}
@media(max-width:760px){#slide-quote-5 .chat-card:before{top:50%;right:5px;font-size:5.5px}}


/* Версия 8.9 — большая kawaii-переработка выбранных глав переписки.
   Новые визуальные композиции построены поверх существующей разметки:
   исходные сообщения, даты, авторы, кнопки и обработчики остаются нетронутыми. */
#slide-quote-1,#slide-quote-2,#slide-quote-3,#slide-quote-4,#slide-quote-5,
#slide-quote-6,#slide-quote-7,#slide-quote-8,#slide-quote-9,#slide-quote-10{
  isolation:isolate;
}
#slide-quote-1 .slide-inner,#slide-quote-2 .slide-inner,#slide-quote-3 .slide-inner,
#slide-quote-4 .slide-inner,#slide-quote-5 .slide-inner,#slide-quote-6 .slide-inner,
#slide-quote-7 .slide-inner,#slide-quote-8 .slide-inner,#slide-quote-9 .slide-inner,
#slide-quote-10 .slide-inner{
  position:relative;
  overflow:hidden;
}
#slide-quote-1 .quote-topline,#slide-quote-2 .quote-topline,#slide-quote-3 .quote-topline,
#slide-quote-4 .quote-topline,#slide-quote-5 .quote-topline,#slide-quote-6 .quote-topline,
#slide-quote-7 .quote-topline,#slide-quote-8 .quote-topline,#slide-quote-9 .quote-topline,
#slide-quote-10 .quote-topline{
  position:relative;z-index:2;
  min-height:38px;padding:5px 8px 10px;
}
#slide-quote-1 .quote-chapter-tag,#slide-quote-2 .quote-chapter-tag,#slide-quote-3 .quote-chapter-tag,
#slide-quote-4 .quote-chapter-tag,#slide-quote-5 .quote-chapter-tag,#slide-quote-6 .quote-chapter-tag,
#slide-quote-7 .quote-chapter-tag,#slide-quote-8 .quote-chapter-tag,#slide-quote-9 .quote-chapter-tag,
#slide-quote-10 .quote-chapter-tag{
  border-radius:999px;padding:8px 13px;font-size:10px;letter-spacing:.1em;
  box-shadow:0 5px 14px rgba(104,75,111,.08);
}
#slide-quote-1 .section-head,#slide-quote-2 .section-head,#slide-quote-3 .section-head,
#slide-quote-4 .section-head,#slide-quote-5 .section-head,#slide-quote-6 .section-head,
#slide-quote-7 .section-head,#slide-quote-8 .section-head,#slide-quote-9 .section-head,
#slide-quote-10 .section-head{position:relative;z-index:2}
#slide-quote-1 .section-head h2,#slide-quote-2 .section-head h2,#slide-quote-3 .section-head h2,
#slide-quote-4 .section-head h2,#slide-quote-5 .section-head h2,#slide-quote-6 .section-head h2,
#slide-quote-7 .section-head h2,#slide-quote-8 .section-head h2,#slide-quote-9 .section-head h2,
#slide-quote-10 .section-head h2{
  letter-spacing:-.035em;text-shadow:0 3px 0 rgba(255,255,255,.55),0 8px 22px rgba(112,79,112,.09);
}
#slide-quote-1 .chat-card,#slide-quote-2 .chat-card,#slide-quote-3 .chat-card,
#slide-quote-4 .chat-card,#slide-quote-5 .chat-card,#slide-quote-6 .chat-card,
#slide-quote-7 .chat-card,#slide-quote-8 .chat-card,#slide-quote-9 .chat-card,
#slide-quote-10 .chat-card{
  position:relative;overflow:hidden;
  transition:transform .28s cubic-bezier(.2,.8,.2,1),box-shadow .28s ease,border-color .28s ease;
}
#slide-quote-1 .chat-card:hover,#slide-quote-2 .chat-card:hover,#slide-quote-3 .chat-card:hover,
#slide-quote-4 .chat-card:hover,#slide-quote-5 .chat-card:hover,#slide-quote-6 .chat-card:hover,
#slide-quote-7 .chat-card:hover,#slide-quote-8 .chat-card:hover,#slide-quote-9 .chat-card:hover,
#slide-quote-10 .chat-card:hover{transform:translateY(-5px) rotate(0deg);z-index:3}
#slide-quote-1 .quote-bottomline,#slide-quote-2 .quote-bottomline,#slide-quote-3 .quote-bottomline,
#slide-quote-4 .quote-bottomline,#slide-quote-5 .quote-bottomline,#slide-quote-6 .quote-bottomline,
#slide-quote-7 .quote-bottomline,#slide-quote-8 .quote-bottomline,#slide-quote-9 .quote-bottomline,
#slide-quote-10 .quote-bottomline{
  position:relative;z-index:2;border-radius:20px;padding:9px 13px;
  box-shadow:0 8px 22px rgba(110,80,113,.07);
}
#slide-quote-1 .quote-bottomline:before,#slide-quote-2 .quote-bottomline:before,
#slide-quote-3 .quote-bottomline:before,#slide-quote-4 .quote-bottomline:before,
#slide-quote-5 .quote-bottomline:before,#slide-quote-6 .quote-bottomline:before,
#slide-quote-7 .quote-bottomline:before,#slide-quote-8 .quote-bottomline:before,
#slide-quote-9 .quote-bottomline:before,#slide-quote-10 .quote-bottomline:before{
  content:'♡';font-family:Georgia,serif;font-size:17px;margin-right:5px;vertical-align:-1px;opacity:.85;
}

/* 11 — тёплое письмо, словно Honda положил его в конверт. */
#slide-quote-1{background:radial-gradient(circle at 8% 12%,#ffd9e8 0,transparent 28%),radial-gradient(circle at 92% 84%,#e9dafa 0,transparent 31%),linear-gradient(145deg,#fff8fb,#ffeef5 52%,#f6efff)}
#slide-quote-1 .slide-inner{
  width:min(1320px,100%);padding:21px 25px 18px;border:2px solid #f4c9dc;border-radius:32px 32px 42px 32px;
  background:linear-gradient(135deg,rgba(255,255,255,.96),rgba(255,246,250,.94));
  box-shadow:0 22px 0 rgba(235,190,211,.18),0 28px 65px rgba(172,105,143,.17);
}
#slide-quote-1 .slide-inner:before{content:'💌';position:absolute;right:26px;top:17px;font-size:34px;transform:rotate(9deg);filter:drop-shadow(0 5px 6px rgba(190,117,153,.22));pointer-events:none}
#slide-quote-1 .slide-inner:after{content:'С ТЕПЛОМ ОТ HONDA 🚤';position:absolute;right:25px;bottom:15px;padding:7px 11px;border:1px dashed #e7b5ca;border-radius:999px;background:#fff2f7;color:#b57794;font-size:8px;font-weight:900;letter-spacing:.12em;transform:rotate(-3deg);pointer-events:none}
#slide-quote-1 .quote-topline{border-bottom:2px dashed #f0c9da}
#slide-quote-1 .quote-chapter-tag{background:linear-gradient(135deg,#ffe4ef,#f4e8ff);color:#ad6f8d}
#slide-quote-1 .section-head h2{color:#a75f83;font-family:Georgia,serif;font-size:clamp(36px,4vw,51px)}
#slide-quote-1 .section-head h2:before{content:'✉ ';font-size:.72em}
#slide-quote-1 .section-head p{color:#a77990}
#slide-quote-1 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:13px}
#slide-quote-1 .chat-card{border:1px solid #efc5d8;border-radius:23px 23px 23px 8px;background:linear-gradient(150deg,#fff,#fff0f6);box-shadow:0 8px 0 rgba(235,190,211,.16),0 13px 25px rgba(187,121,153,.1)}
#slide-quote-1 .chat-card:nth-child(odd){transform:rotate(-.7deg)}
#slide-quote-1 .chat-card:nth-child(even){transform:rotate(.7deg);background:linear-gradient(150deg,#fff,#f8f1ff)}
#slide-quote-1 .chat-card:first-child{grid-column:span 2;min-height:150px;border:2px solid #e8adc7;background:linear-gradient(135deg,#fff8fb,#ffe8f2);transform:rotate(-.35deg)}
#slide-quote-1 .chat-card:first-child .chat-text{font-size:clamp(21px,2vw,28px);line-height:1.35;color:#88526f}
#slide-quote-1 .chat-card:before{content:'♡';position:absolute;right:13px;bottom:7px;top:auto;color:#e5a5c1;font-size:20px;opacity:.58}
#slide-quote-1 .quote-bottomline{background:#fff5f9;border:1px dashed #e9bfd2;color:#a86f8a}

/* 13 — альбом воспоминаний: бумажные карточки, washi tape и наклейки. */
#slide-quote-2{background:radial-gradient(circle at 12% 18%,#f9dce8 0,transparent 30%),radial-gradient(circle at 88% 78%,#e2daf6 0,transparent 32%),linear-gradient(145deg,#fff9f4,#f8eff8 60%,#fff5ed)}
#slide-quote-2 .slide-inner{
  width:min(1320px,100%);padding:22px 25px 19px;border:1px solid #ead8e8;border-radius:23px;
  background:repeating-linear-gradient(0deg,rgba(202,177,200,.035) 0 1px,transparent 1px 5px),rgba(255,252,250,.92);
  box-shadow:0 17px 0 rgba(210,186,211,.19),0 28px 60px rgba(134,104,144,.15);
}
#slide-quote-2 .slide-inner:before{content:'📒';position:absolute;right:25px;top:14px;font-size:35px;transform:rotate(9deg);filter:drop-shadow(0 5px 5px rgba(120,90,135,.16))}
#slide-quote-2 .slide-inner:after{content:'НАШИ МАЛЕНЬКИЕ МОМЕНТЫ';position:absolute;left:25px;bottom:13px;color:#a88eae;font-size:8px;font-weight:900;letter-spacing:.16em}
#slide-quote-2 .quote-topline{border-bottom:1px dashed #dfcbdc}
#slide-quote-2 .quote-chapter-tag{background:#f1e8f4;color:#92759b}
#slide-quote-2 .section-head h2{color:#8f7197;font-family:Georgia,serif;font-size:clamp(34px,3.8vw,48px)}
#slide-quote-2 .section-head h2:before{content:'📷 ';font-size:.72em}
#slide-quote-2 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:17px 15px;padding:7px 5px}
#slide-quote-2 .chat-card{min-height:138px;padding:17px 16px 13px;border:1px solid #e8d8e6;border-radius:7px;background:#fffdfb;box-shadow:4px 5px 0 #e9dce9,0 12px 24px rgba(133,105,143,.11)}
#slide-quote-2 .chat-card:before{content:'';position:absolute;left:calc(50% - 34px);right:auto;top:-7px;width:68px;height:17px;border-radius:3px;background:rgba(244,199,217,.78);transform:rotate(-3deg);box-shadow:0 2px 3px rgba(100,70,95,.07)}
#slide-quote-2 .chat-card:nth-child(2n):before{background:rgba(208,198,235,.78);transform:rotate(3deg)}
#slide-quote-2 .chat-card:nth-child(3n){transform:rotate(1.1deg)}
#slide-quote-2 .chat-card:nth-child(3n+1){transform:rotate(-1.1deg)}
#slide-quote-2 .chat-card:nth-child(3n+2){transform:translateY(5px) rotate(.3deg)}
#slide-quote-2 .chat-card:nth-child(odd){background:linear-gradient(155deg,#fff,#fff7f9)}
#slide-quote-2 .chat-card:nth-child(even){background:linear-gradient(155deg,#fff,#f7f3ff)}
#slide-quote-2 .chat-card:after{content:'✿';position:absolute;right:10px;bottom:7px;top:auto;color:#d99cba;font-size:17px;opacity:.72}
#slide-quote-2 .quote-bottomline{background:#f6eff7;border:1px dashed #ddcce0;color:#96799d}

/* 14 — волшебная ночь: луна, созвездия и карточки-светлячки. */
#slide-quote-3{background:radial-gradient(circle at 80% 18%,rgba(255,225,171,.24) 0 2%,transparent 18%),radial-gradient(circle at 18% 82%,rgba(176,157,255,.24),transparent 30%),linear-gradient(145deg,#222345,#34305b 55%,#242544)}
#slide-quote-3 .slide-inner{width:min(1300px,100%);padding:20px 24px 17px;border:1px solid rgba(218,204,255,.3);border-radius:30px;background:linear-gradient(145deg,rgba(43,39,76,.93),rgba(33,34,65,.93));box-shadow:0 0 0 7px rgba(208,189,255,.06),0 25px 65px rgba(7,8,29,.35)}
#slide-quote-3 .slide-inner:before{content:'🌙';position:absolute;right:28px;top:7px;font-size:44px;filter:drop-shadow(0 0 18px rgba(255,226,174,.55));animation:nightMoonFloat 5s ease-in-out infinite}
#slide-quote-3 .slide-inner:after{content:'✦   ·   ✧     ·      ✦';position:absolute;right:34px;bottom:13px;color:#e9d8ff;font-size:17px;letter-spacing:13px;opacity:.72}
@keyframes nightMoonFloat{0%,100%{transform:translateY(0) rotate(-5deg)}50%{transform:translateY(-6px) rotate(4deg)}}
#slide-quote-3 .quote-topline{border-bottom:1px solid rgba(223,211,255,.19)}
#slide-quote-3 .quote-chapter-tag{background:rgba(204,187,255,.15);border:1px solid rgba(230,216,255,.3);color:#eadfff}
#slide-quote-3 .section-head h2{font-size:clamp(35px,4vw,50px);color:#ffe8b7;text-shadow:0 0 23px rgba(255,224,174,.3)}
#slide-quote-3 .section-head h2:before{content:'☾ ';color:#ffe3a8}
#slide-quote-3 .section-head p{color:#ddd3f8}
#slide-quote-3 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:13px}
#slide-quote-3 .chat-card{min-height:138px;padding:14px 15px 12px;border:1px solid rgba(231,221,255,.68);border-radius:19px;background:linear-gradient(145deg,#fffaf0,#f1eaff);box-shadow:0 0 0 3px rgba(199,180,255,.08),0 10px 27px rgba(8,7,30,.3)}
#slide-quote-3 .chat-card:nth-child(2n){background:linear-gradient(145deg,#fff9f3,#e9e9ff)}
#slide-quote-3 .chat-card:before{content:'✦';position:absolute;right:11px;bottom:7px;top:auto;color:#c39de8;font-size:21px}
#slide-quote-3 .chat-card:after{content:'☾';position:absolute;right:34px;bottom:9px;top:auto;color:#dfb879;font-size:15px}
#slide-quote-3 .quote-bottomline{background:rgba(222,212,255,.11);border:1px solid rgba(226,211,255,.26);color:#efe4ff}

/* 16 — сладкая открытка: персиковый рассвет, облака и конфетные карточки. */
#slide-quote-4{background:radial-gradient(ellipse at 50% 100%,#ffd5ba 0,transparent 47%),radial-gradient(circle at 8% 13%,#ffcfe0 0,transparent 29%),radial-gradient(circle at 95% 16%,#fff0c9 0,transparent 24%),linear-gradient(145deg,#fffaf4,#ffedf0 55%,#fff4e5)}
#slide-quote-4 .slide-inner{width:min(1320px,100%);padding:22px 25px 18px;border:2px solid #f6d2c8;border-radius:40px 28px 40px 28px;background:rgba(255,255,255,.78);box-shadow:0 16px 0 rgba(249,202,191,.2),0 28px 60px rgba(188,128,117,.15)}
#slide-quote-4 .slide-inner:before{content:'🍑';position:absolute;right:28px;top:9px;font-size:34px;transform:rotate(9deg);filter:drop-shadow(0 5px 5px rgba(195,127,116,.15))}
#slide-quote-4 .slide-inner:after{content:'SWEET LITTLE MOMENTS';position:absolute;left:27px;bottom:13px;color:#c28a84;font-size:8px;font-weight:900;letter-spacing:.18em}
#slide-quote-4 .quote-chapter-tag{background:#fff0e8;color:#bc8580;border:1px solid #f5d6ca}
#slide-quote-4 .section-head h2{color:#b16f79;font-size:clamp(35px,3.9vw,49px)}
#slide-quote-4 .section-head h2:before{content:'🍬 ';font-size:.72em}
#slide-quote-4 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
#slide-quote-4 .chat-card{min-height:132px;padding:15px 16px 12px;border:1px solid #f1d4ca;border-radius:25px 25px 9px 25px;background:linear-gradient(150deg,#fff,#fff0f0);box-shadow:0 8px 0 rgba(245,204,196,.35),0 13px 24px rgba(187,127,111,.1)}
#slide-quote-4 .chat-card:nth-child(3n+2){background:linear-gradient(150deg,#fff,#fff6dc);border-color:#f1e0bb}
#slide-quote-4 .chat-card:nth-child(3n){background:linear-gradient(150deg,#fff,#f5edff);border-color:#e2d6ef}
#slide-quote-4 .chat-card:before{content:'✿';position:absolute;top:auto;right:11px;bottom:7px;color:#e1a3aa;font-size:18px}
#slide-quote-4 .quote-bottomline{background:#fff2ed;border:1px solid #f2d5cb;color:#ae7c77}

/* 17 — радиостанция дружбы: световые сигналы Honda и Связи. */
#slide-quote-5{background:radial-gradient(circle at 8% 12%,#c9f3df 0,transparent 29%),radial-gradient(circle at 92% 80%,#e0dbfb 0,transparent 31%),linear-gradient(145deg,#f8fff8,#e8f8ef 52%,#f2efff)}
#slide-quote-5 .slide-inner{width:min(1320px,100%);padding:22px 25px 18px;border:2px solid #cae7d5;border-radius:34px;background:linear-gradient(145deg,rgba(255,255,255,.93),rgba(241,252,245,.94));box-shadow:0 0 0 7px rgba(159,216,183,.12),0 25px 60px rgba(88,142,108,.14)}
#slide-quote-5 .slide-inner:before{content:'📡';position:absolute;right:28px;top:8px;font-size:38px;filter:drop-shadow(0 5px 7px rgba(93,143,108,.16))}
#slide-quote-5 .slide-inner:after{content:'●  СВЯЗЬ УСТАНОВЛЕНА';position:absolute;right:25px;bottom:13px;color:#78a88a;font-size:8px;font-weight:900;letter-spacing:.15em}
#slide-quote-5 .quote-chapter-tag{background:#e2f5e8;border:1px solid #c8e6d2;color:#638a72}
#slide-quote-5 .section-head h2{color:#5d8b72;font-size:clamp(35px,3.9vw,49px)}
#slide-quote-5 .section-head h2:before{content:'📶 ';font-size:.72em}
#slide-quote-5 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:13px}
#slide-quote-5 .chat-card{min-height:132px;padding:15px 16px 12px;border:1px solid #cce5d4;border-radius:22px;background:linear-gradient(145deg,#fff,#f0fff4);box-shadow:0 8px 0 rgba(173,216,185,.24),0 12px 24px rgba(92,142,107,.1)}
#slide-quote-5 .chat-card.from-honda{border-left:6px solid #e7a9c7}
#slide-quote-5 .chat-card.from-svyaz{border-right:6px solid #9abfa6;background:linear-gradient(145deg,#fff,#f1f0ff)}
#slide-quote-5 .chat-card:before{content:'〰';position:absolute;top:auto;right:10px;bottom:7px;color:#83b495;font-size:21px;letter-spacing:-5px}
#slide-quote-5 .quote-bottomline{background:#e6f6eb;border:1px solid #cde7d5;color:#648a72}

/* 18 — пузырьковый чат: реплики словно прыгают навстречу друг другу. */
#slide-quote-6{background:radial-gradient(circle at 10% 12%,#d4eaff 0,transparent 30%),radial-gradient(circle at 90% 85%,#f7dff0 0,transparent 31%),linear-gradient(145deg,#f5faff,#edf3ff 55%,#fff2f8)}
#slide-quote-6 .slide-inner{width:min(1210px,100%);padding:22px 27px 19px;border:2px solid #d5e0f6;border-radius:36px 36px 36px 12px;background:linear-gradient(145deg,rgba(255,255,255,.95),rgba(245,247,255,.94));box-shadow:0 17px 0 rgba(194,208,239,.23),0 28px 60px rgba(102,125,170,.15)}
#slide-quote-6 .slide-inner:before{content:'💬';position:absolute;right:26px;top:9px;font-size:39px;transform:rotate(7deg);filter:drop-shadow(0 5px 7px rgba(111,131,176,.16))}
#slide-quote-6 .slide-inner:after{content:'ПИНГ  ♥  ПОНГ  ♥  ПИНГ';position:absolute;left:27px;bottom:13px;color:#90a2c5;font-size:8px;font-weight:900;letter-spacing:.16em}
#slide-quote-6 .quote-chapter-tag{background:#e6efff;border:1px solid #d1def6;color:#738cb8}
#slide-quote-6 .section-head h2{color:#7189b4;font-size:clamp(34px,3.8vw,47px)}
#slide-quote-6 .section-head h2:before{content:'💬 ';font-size:.72em}
#slide-quote-6 .chat-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 25px;max-width:1000px;margin:0 auto;position:relative;padding:5px 7px}
#slide-quote-6 .chat-grid:before{content:'♡  ♡  ♡';position:absolute;left:calc(50% - 18px);top:12%;bottom:12%;display:flex;flex-direction:column;justify-content:space-around;color:#b4a9d8;font-size:17px;z-index:0}
#slide-quote-6 .chat-card{width:95%;min-height:120px;padding:14px 16px 12px;border:2px solid #d6e2f5;border-radius:22px 22px 22px 7px;background:linear-gradient(145deg,#fff,#edf5ff);box-shadow:0 8px 0 rgba(196,212,240,.3),0 12px 22px rgba(109,131,176,.1);z-index:1}
#slide-quote-6 .chat-card:nth-child(odd){justify-self:end;transform:rotate(-.6deg)}
#slide-quote-6 .chat-card:nth-child(even){justify-self:start;transform:rotate(.6deg)}
#slide-quote-6 .chat-card.from-honda{border-color:#edc9dc;border-bottom-left-radius:7px;background:linear-gradient(145deg,#fff,#fff0f6)}
#slide-quote-6 .chat-card.from-svyaz{border-color:#d6d2ef;border-bottom-right-radius:7px;background:linear-gradient(145deg,#fff,#f2efff)}
#slide-quote-6 .chat-card:before{content:'🚤';position:absolute;top:auto;left:auto;right:11px;bottom:7px;font-size:15px;opacity:.48}
#slide-quote-6 .chat-card.from-svyaz:before{content:'🤙'}
#slide-quote-6 .quote-bottomline{background:#edf2ff;border:1px solid #d6e0f4;color:#7286ab}

/* 20 — социальная лента: посты с сердечками, реакциями и мягкими аватарными плашками. */
#slide-quote-7{background:radial-gradient(circle at 10% 8%,#ffdecf 0,transparent 29%),radial-gradient(circle at 92% 88%,#eadcff 0,transparent 31%),linear-gradient(145deg,#fff9f3,#fff0e7 56%,#f6efff)}
#slide-quote-7 .slide-inner{width:min(1330px,100%);padding:22px 25px 18px;border:1px solid #f0d7c8;border-radius:35px;background:linear-gradient(145deg,rgba(255,255,255,.94),rgba(255,248,241,.92));box-shadow:0 15px 0 rgba(240,202,180,.2),0 28px 62px rgba(174,123,93,.14)}
#slide-quote-7 .slide-inner:before{content:'📱';position:absolute;right:28px;top:8px;font-size:37px;transform:rotate(8deg);filter:drop-shadow(0 5px 6px rgba(184,123,96,.18))}
#slide-quote-7 .slide-inner:after{content:'ЛЕНТА ХОРОШИХ МОМЕНТОВ';position:absolute;left:26px;bottom:13px;color:#b98c78;font-size:8px;font-weight:900;letter-spacing:.16em}
#slide-quote-7 .quote-chapter-tag{background:#fff0e7;border:1px solid #f2d8c8;color:#b47e68}
#slide-quote-7 .section-head h2{color:#ab755f;font-size:clamp(35px,4vw,49px)}
#slide-quote-7 .section-head h2:before{content:'📷 ';font-size:.7em}
#slide-quote-7 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
#slide-quote-7 .chat-card{min-height:137px;padding:15px 16px 13px;border:1px solid #f1dccf;border-radius:23px;background:#fff;box-shadow:0 7px 0 rgba(243,212,195,.28),0 13px 24px rgba(167,119,90,.1)}
#slide-quote-7 .chat-card:nth-child(3n+2){background:linear-gradient(145deg,#fff,#fff2f7);border-color:#eed3e2}
#slide-quote-7 .chat-card:nth-child(3n){background:linear-gradient(145deg,#fff,#f4efff);border-color:#e3d8ef}
#slide-quote-7 .chat-card:before{content:'♡  НРАВИТСЯ';position:absolute;bottom:8px;right:12px;top:auto;color:#d58fa6;font-size:8px;font-weight:900;letter-spacing:.1em}
#slide-quote-7 .chat-card:after{content:'♡';position:absolute;top:8px;right:10px;color:#ee9db5;font-size:17px}
#slide-quote-7 .chat-card-foot{padding-right:60px}
#slide-quote-7 .quote-bottomline{background:#fff0e8;border:1px solid #f1d7c7;color:#a77b68}

/* 21 — комикс: крупные панели, облачка и весёлые наклоны. */
#slide-quote-8{background:radial-gradient(circle at 15% 15%,#ffe4a8 0,transparent 26%),radial-gradient(circle at 85% 15%,#ffd8e9 0,transparent 28%),radial-gradient(circle at 90% 90%,#dcd3ff 0,transparent 29%),linear-gradient(145deg,#fff9e9,#fff0f5 52%,#f2edff)}
#slide-quote-8 .slide-inner{width:min(1340px,100%);padding:22px 26px 19px;border:3px solid #8874a7;border-radius:22px;background:rgba(255,255,255,.9);box-shadow:7px 8px 0 rgba(131,105,159,.22),0 28px 58px rgba(121,97,145,.14)}
#slide-quote-8 .slide-inner:before{content:'✨';position:absolute;right:25px;top:9px;font-size:37px;transform:rotate(12deg)}
#slide-quote-8 .slide-inner:after{content:'ХИХИ  •  АХАХ  •  ХАХА';position:absolute;right:27px;bottom:14px;color:#9c81ac;font-weight:1000;font-size:9px;letter-spacing:.14em;transform:rotate(-2deg)}
#slide-quote-8 .quote-chapter-tag{background:#f2eaff;border:2px solid #d9c8ef;color:#9277aa}
#slide-quote-8 .section-head h2{color:#80658f;font-size:clamp(36px,4vw,50px)}
#slide-quote-8 .section-head h2:before{content:'💥 ';font-size:.72em}
#slide-quote-8 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:15px}
#slide-quote-8 .chat-card{min-height:139px;padding:16px 16px 13px;border:2px solid #bba8da;border-radius:22px 22px 22px 7px;background:linear-gradient(145deg,#fff,#f2ebff);box-shadow:5px 6px 0 rgba(169,146,197,.25)}
#slide-quote-8 .chat-card:nth-child(even){border-color:#e6aec8;border-radius:22px 22px 7px 22px;background:linear-gradient(145deg,#fff,#fff0f6);box-shadow:5px 6px 0 rgba(225,169,196,.24)}
#slide-quote-8 .chat-card:nth-child(3n){border-color:#f0d093;background:linear-gradient(145deg,#fff,#fff7df)}
#slide-quote-8 .chat-card:before{content:'✦';position:absolute;right:10px;bottom:7px;top:auto;color:#ba99d7;font-size:19px}
#slide-quote-8 .chat-card:nth-child(even):before{content:'♡';color:#dc92b4}
#slide-quote-8 .chat-card:after{content:'АХА!';position:absolute;top:7px;right:10px;left:auto;color:#b18ac8;font-size:8px;font-weight:1000;letter-spacing:.1em;transform:rotate(7deg)}
#slide-quote-8 .quote-bottomline{background:#f7efff;border:2px solid #dfd0ef;color:#8b719f}

/* 22 — журнал связи: карточки как аккуратные уведомления о том, что вы рядом. */
#slide-quote-9{background:radial-gradient(circle at 9% 12%,#cfefff 0,transparent 27%),radial-gradient(circle at 90% 82%,#f7dff0 0,transparent 31%),linear-gradient(145deg,#f7fdff,#edf7ff 55%,#fff2f8)}
#slide-quote-9 .slide-inner{width:min(1380px,100%);padding:22px 25px 18px;border:2px solid #d4e8f3;border-radius:28px 38px 28px 38px;background:linear-gradient(145deg,rgba(255,255,255,.96),rgba(244,250,255,.93));box-shadow:0 15px 0 rgba(190,220,238,.22),0 28px 62px rgba(89,138,166,.14)}
#slide-quote-9 .slide-inner:before{content:'☎️';position:absolute;right:26px;top:9px;font-size:37px;transform:rotate(-10deg);filter:drop-shadow(0 5px 6px rgba(89,138,166,.16))}
#slide-quote-9 .slide-inner:after{content:'ВСЕГДА НА СВЯЗИ  •  24/7';position:absolute;left:25px;bottom:13px;color:#7a9fb2;font-size:8px;font-weight:900;letter-spacing:.15em}
#slide-quote-9 .quote-chapter-tag{background:#e6f5fc;border:1px solid #cfe7f3;color:#6b92a8}
#slide-quote-9 .section-head h2{color:#648ba4;font-size:clamp(34px,3.8vw,47px)}
#slide-quote-9 .section-head h2:before{content:'☎️ ';font-size:.7em}
#slide-quote-9 .chat-grid{grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
#slide-quote-9 .chat-card{min-height:133px;padding:14px 14px 12px;border:1px solid #d6e8f1;border-radius:18px;background:linear-gradient(145deg,#fff,#edf8ff);box-shadow:0 7px 0 rgba(194,222,238,.27),0 12px 23px rgba(90,139,166,.09)}
#slide-quote-9 .chat-card:nth-child(3n+2){background:linear-gradient(145deg,#fff,#f7effc);border-color:#e6d9ef}
#slide-quote-9 .chat-card:before{content:'●';position:absolute;top:auto;left:12px;bottom:9px;color:#7dc4a0;font-size:10px;text-shadow:0 0 0 4px rgba(125,196,160,.15)}
#slide-quote-9 .chat-card:after{content:'НА СВЯЗИ';top:auto;bottom:10px;right:12px;font-size:7px;letter-spacing:.13em;color:#7299ae;opacity:.8}
#slide-quote-9 .chat-card-foot{padding-right:57px}
#slide-quote-9 .quote-bottomline{background:#e9f6fc;border:1px solid #d0e7f2;color:#6e91a5}

/* 24 — открытки: каждая реплика как отдельная маленькая посылка. */
#slide-quote-10{background:radial-gradient(circle at 10% 12%,#ffd9e8 0,transparent 28%),radial-gradient(circle at 92% 86%,#dcd8fa 0,transparent 32%),linear-gradient(145deg,#fff9fb,#fff0f4 54%,#f2efff)}
#slide-quote-10 .slide-inner{width:min(1340px,100%);padding:22px 26px 19px;border:1px solid #edc9da;border-radius:26px;background:repeating-linear-gradient(135deg,rgba(231,196,215,.07) 0 2px,transparent 2px 11px),rgba(255,252,252,.94);box-shadow:0 18px 0 rgba(235,192,213,.2),0 28px 60px rgba(169,111,146,.15)}
#slide-quote-10 .slide-inner:before{content:'💌';position:absolute;right:27px;top:9px;font-size:39px;transform:rotate(8deg);filter:drop-shadow(0 5px 7px rgba(175,107,145,.17))}
#slide-quote-10 .slide-inner:after{content:'ОТКРЫТКИ, КОТОРЫЕ ХОЧЕТСЯ ХРАНИТЬ';position:absolute;left:26px;bottom:13px;color:#b17d99;font-size:8px;font-weight:900;letter-spacing:.15em}
#slide-quote-10 .quote-chapter-tag{background:#ffedf4;border:1px solid #efd0df;color:#a96e89}
#slide-quote-10 .section-head h2{color:#a66683;font-size:clamp(35px,3.9vw,48px)}
#slide-quote-10 .section-head h2:before{content:'🎀 ';font-size:.72em}
#slide-quote-10 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
#slide-quote-10 .chat-card{min-height:137px;padding:17px 17px 13px;border:1px solid #edd0df;border-radius:18px 7px 18px 18px;background:linear-gradient(150deg,#fff,#fff0f6);box-shadow:0 7px 0 rgba(230,188,207,.24),0 13px 23px rgba(169,111,146,.1)}
#slide-quote-10 .chat-card:nth-child(3n+2){background:linear-gradient(150deg,#fff,#f3efff);border-color:#dfd5f0}
#slide-quote-10 .chat-card:nth-child(3n){background:linear-gradient(150deg,#fff,#fff6e8);border-color:#f0dfc6}
#slide-quote-10 .chat-card:before{content:'✉';position:absolute;top:auto;left:12px;bottom:7px;color:#ce8cab;font-size:17px}
#slide-quote-10 .chat-card:after{content:'♡';position:absolute;top:7px;right:10px;color:#dfa0bb;font-size:17px}
#slide-quote-10 .chat-card-foot{padding-left:22px}
#slide-quote-10 .quote-bottomline{background:#fff0f6;border:1px dashed #e8c5d7;color:#a36d87}

/* Планшеты: сохраняем выразительные сетки, не ужимаем текст. */
@media(max-width:1100px) and (min-width:761px){
 #slide-quote-1 .chat-grid,#slide-quote-2 .chat-grid,#slide-quote-3 .chat-grid,
 #slide-quote-4 .chat-grid,#slide-quote-5 .chat-grid,#slide-quote-7 .chat-grid,
 #slide-quote-8 .chat-grid,#slide-quote-10 .chat-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
 #slide-quote-1 .chat-card:first-child{grid-column:span 2}
 #slide-quote-9 .chat-grid{grid-template-columns:repeat(3,minmax(0,1fr))}
 #slide-quote-2 .chat-card{min-height:130px}
 #slide-quote-3 .chat-card{min-height:126px}
 #slide-quote-6 .chat-grid{gap:10px 17px}
}
/* Телефон: большие свайп-карточки и компактная сцена без вертикального переполнения. */
@media(max-width:760px){
 #slide-quote-1 .slide-inner,#slide-quote-2 .slide-inner,#slide-quote-3 .slide-inner,
 #slide-quote-4 .slide-inner,#slide-quote-5 .slide-inner,#slide-quote-6 .slide-inner,
 #slide-quote-7 .slide-inner,#slide-quote-8 .slide-inner,#slide-quote-9 .slide-inner,
 #slide-quote-10 .slide-inner{padding:12px 12px 10px;border-radius:23px}
 #slide-quote-1 .slide-inner:before,#slide-quote-2 .slide-inner:before,#slide-quote-3 .slide-inner:before,
 #slide-quote-4 .slide-inner:before,#slide-quote-5 .slide-inner:before,#slide-quote-6 .slide-inner:before,
 #slide-quote-7 .slide-inner:before,#slide-quote-8 .slide-inner:before,#slide-quote-9 .slide-inner:before,
 #slide-quote-10 .slide-inner:before{font-size:25px;right:14px;top:8px}
 #slide-quote-1 .slide-inner:after,#slide-quote-2 .slide-inner:after,#slide-quote-3 .slide-inner:after,
 #slide-quote-4 .slide-inner:after,#slide-quote-5 .slide-inner:after,#slide-quote-6 .slide-inner:after,
 #slide-quote-7 .slide-inner:after,#slide-quote-8 .slide-inner:after,#slide-quote-9 .slide-inner:after,
 #slide-quote-10 .slide-inner:after{font-size:6.5px;left:13px;right:13px;bottom:7px;letter-spacing:.1em}
 #slide-quote-1 .section-head h2,#slide-quote-2 .section-head h2,#slide-quote-3 .section-head h2,
 #slide-quote-4 .section-head h2,#slide-quote-5 .section-head h2,#slide-quote-6 .section-head h2,
 #slide-quote-7 .section-head h2,#slide-quote-8 .section-head h2,#slide-quote-9 .section-head h2,
 #slide-quote-10 .section-head h2{font-size:clamp(25px,6.2vw,34px);line-height:1.12}
 #slide-quote-1 .chat-card,#slide-quote-2 .chat-card,#slide-quote-3 .chat-card,
 #slide-quote-4 .chat-card,#slide-quote-5 .chat-card,#slide-quote-6 .chat-card,
 #slide-quote-7 .chat-card,#slide-quote-8 .chat-card,#slide-quote-9 .chat-card,
 #slide-quote-10 .chat-card{transform:none;min-height:128px;padding:12px 13px 10px;border-radius:18px}
 #slide-quote-1 .chat-card:first-child{min-height:140px}
 #slide-quote-1 .chat-card:first-child .chat-text{font-size:17px}
 #slide-quote-2 .chat-card:before{left:calc(50% - 25px);width:50px;height:14px}
 #slide-quote-6 .chat-grid{display:flex;flex-direction:row;gap:9px;max-width:none;overflow-x:auto;overflow-y:hidden;padding:5px 4px 12px;scroll-snap-type:x mandatory;scrollbar-width:thin;overscroll-behavior-x:contain}
 #slide-quote-6 .chat-grid:before{display:none}
 #slide-quote-6 .chat-card{flex:0 0 84%;width:84%;min-height:136px;scroll-snap-align:start}
 #slide-quote-6 .chat-card:nth-child(odd),#slide-quote-6 .chat-card:nth-child(even){transform:none}
 #slide-quote-3 .slide-inner{background:linear-gradient(145deg,rgba(43,39,76,.96),rgba(33,34,65,.96))}
 #slide-quote-3 .chat-card{min-height:132px}
 #slide-quote-7 .chat-card:before{font-size:7px}
 #slide-quote-8 .chat-card{min-height:132px}
 #slide-quote-9 .chat-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
 #slide-quote-10 .chat-card{min-height:132px}
}
@media(max-width:420px){
 #slide-quote-1 .chat-grid,#slide-quote-2 .chat-grid,#slide-quote-3 .chat-grid,
 #slide-quote-4 .chat-grid,#slide-quote-5 .chat-grid,#slide-quote-7 .chat-grid,
 #slide-quote-8 .chat-grid,#slide-quote-9 .chat-grid,#slide-quote-10 .chat-grid{
  display:flex;flex-direction:row;gap:9px;overflow-x:auto;overflow-y:hidden;padding:5px 4px 11px;
  scroll-snap-type:x mandatory;scrollbar-width:thin;overscroll-behavior-x:contain;
 }
 #slide-quote-1 .chat-card,#slide-quote-2 .chat-card,#slide-quote-3 .chat-card,
 #slide-quote-4 .chat-card,#slide-quote-5 .chat-card,#slide-quote-7 .chat-card,
 #slide-quote-8 .chat-card,#slide-quote-9 .chat-card,#slide-quote-10 .chat-card{
  flex:0 0 86%;width:86%;min-height:142px;scroll-snap-align:start;transform:none;
 }
 #slide-quote-1 .chat-card:first-child{flex-basis:86%;min-height:145px}
 #slide-quote-1 .chat-card:first-child .chat-text{font-size:16px}
 #slide-quote-9 .chat-card{min-height:145px}
}
@media(prefers-reduced-motion:reduce){
 #slide-quote-1 .chat-card,#slide-quote-2 .chat-card,#slide-quote-3 .chat-card,
 #slide-quote-4 .chat-card,#slide-quote-5 .chat-card,#slide-quote-6 .chat-card,
 #slide-quote-7 .chat-card,#slide-quote-8 .chat-card,#slide-quote-9 .chat-card,
 #slide-quote-10 .chat-card,#slide-quote-3 .slide-inner:before{transition:none!important;animation:none!important}
}


/* Дополнительный kawaii-слой: выразительные персонажи, более яркие акценты и разные формы карточек. */
#slide-quote-1 .section-head:before,#slide-quote-2 .section-head:before,#slide-quote-3 .section-head:before,
#slide-quote-4 .section-head:before,#slide-quote-5 .section-head:before,#slide-quote-6 .section-head:before,
#slide-quote-7 .section-head:before,#slide-quote-8 .section-head:before,#slide-quote-9 .section-head:before,
#slide-quote-10 .section-head:before{
  position:absolute;right:18px;bottom:-3px;z-index:2;
  font-size:clamp(34px,4vw,54px);line-height:1;
  filter:drop-shadow(0 7px 8px rgba(111,77,116,.17));
  transform:rotate(8deg);pointer-events:none;
}
#slide-quote-1 .section-head:before{content:'🧸'}
#slide-quote-2 .section-head:before{content:'🎀'}
#slide-quote-3 .section-head:before{content:'🐰'}
#slide-quote-4 .section-head:before{content:'🍓'}
#slide-quote-5 .section-head:before{content:'📻'}
#slide-quote-6 .section-head:before{content:'💬'}
#slide-quote-7 .section-head:before{content:'🐻‍❄️'}
#slide-quote-8 .section-head:before{content:'💥'}
#slide-quote-9 .section-head:before{content:'☎️'}
#slide-quote-10 .section-head:before{content:'🐰'}
#slide-quote-1 .chat-text,#slide-quote-2 .chat-text,#slide-quote-3 .chat-text,
#slide-quote-4 .chat-text,#slide-quote-5 .chat-text,#slide-quote-6 .chat-text,
#slide-quote-7 .chat-text,#slide-quote-8 .chat-text,#slide-quote-9 .chat-text,
#slide-quote-10 .chat-text{font-weight:600;letter-spacing:-.01em}
#slide-quote-1 .chat-head b,#slide-quote-2 .chat-head b,#slide-quote-3 .chat-head b,
#slide-quote-4 .chat-head b,#slide-quote-5 .chat-head b,#slide-quote-6 .chat-head b,
#slide-quote-7 .chat-head b,#slide-quote-8 .chat-head b,#slide-quote-9 .chat-head b,
#slide-quote-10 .chat-head b{font-weight:900}
#slide-quote-1 .chat-card .quote-avatar,#slide-quote-2 .chat-card .quote-avatar,
#slide-quote-3 .chat-card .quote-avatar,#slide-quote-4 .chat-card .quote-avatar,
#slide-quote-5 .chat-card .quote-avatar,#slide-quote-6 .chat-card .quote-avatar,
#slide-quote-7 .chat-card .quote-avatar,#slide-quote-8 .chat-card .quote-avatar,
#slide-quote-9 .chat-card .quote-avatar,#slide-quote-10 .chat-card .quote-avatar{
  box-shadow:0 3px 0 rgba(255,255,255,.9),0 5px 12px rgba(123,88,124,.12);
  border:1px solid rgba(255,255,255,.92);
}
#slide-quote-1 .chat-card{box-shadow:0 8px 0 rgba(235,190,211,.2),0 15px 28px rgba(187,121,153,.13)}
#slide-quote-1 .chat-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:13px 15px}
#slide-quote-1 .chat-card:first-child{grid-column:span 2;min-height:145px}
#slide-quote-1 .chat-card:nth-child(2){transform:translateY(4px) rotate(1deg)}
#slide-quote-1 .chat-card:nth-child(3){transform:translateY(-3px) rotate(-1deg)}
#slide-quote-1 .chat-card:nth-child(4){transform:translateY(2px) rotate(-.7deg)}
#slide-quote-1 .chat-card:nth-child(5){transform:translateY(-2px) rotate(.8deg)}
#slide-quote-1 .section-head:before{right:28px;bottom:-8px;font-size:58px}
#slide-quote-2 .chat-card:nth-child(3n){transform:rotate(1.7deg) translateY(3px)}
#slide-quote-2 .chat-card:nth-child(3n+1){transform:rotate(-1.6deg) translateY(-2px)}
#slide-quote-2 .chat-card:nth-child(3n+2){transform:rotate(.8deg) translateY(6px)}
#slide-quote-2 .chat-card{box-shadow:4px 6px 0 #e7d8e8,0 13px 24px rgba(133,105,143,.15)}
#slide-quote-2 .chat-card:after{content:'🌼';right:10px;bottom:8px;top:auto;font-size:16px;opacity:.9}
#slide-quote-2 .section-head:before{right:23px;bottom:-8px}
#slide-quote-3 .slide-inner{box-shadow:0 0 0 7px rgba(208,189,255,.08),0 0 40px rgba(144,123,222,.2),0 28px 65px rgba(7,8,29,.38)}
#slide-quote-3 .chat-grid{position:relative}
#slide-quote-3 .chat-card{box-shadow:0 0 0 3px rgba(199,180,255,.1),0 0 19px rgba(221,199,255,.14),0 11px 26px rgba(8,7,30,.31)}
#slide-quote-3 .chat-card:nth-child(odd){transform:translateY(-3px)}
#slide-quote-3 .chat-card:nth-child(even){transform:translateY(4px)}
#slide-quote-3 .chat-card:before{content:'✨';font-size:16px;right:9px;bottom:8px}
#slide-quote-3 .section-head:before{right:30px;bottom:-7px;filter:drop-shadow(0 0 14px rgba(255,229,178,.34))}
#slide-quote-4 .chat-card{box-shadow:0 8px 0 rgba(245,204,196,.34),0 15px 25px rgba(187,127,111,.13)}
#slide-quote-4 .chat-card:nth-child(odd){transform:rotate(-.8deg)}
#slide-quote-4 .chat-card:nth-child(even){transform:rotate(.9deg)}
#slide-quote-4 .chat-card:after{content:'♡';top:auto;bottom:8px;right:13px;color:#ed9cae;font-size:20px}
#slide-quote-4 .section-head:before{right:27px;bottom:-8px}
#slide-quote-5 .chat-card{box-shadow:0 8px 0 rgba(173,216,185,.24),0 15px 26px rgba(92,142,107,.13)}
#slide-quote-5 .chat-card:nth-child(3n+1){transform:translateY(-3px)}
#slide-quote-5 .chat-card:nth-child(3n+2){transform:translateY(4px)}
#slide-quote-5 .chat-card:nth-child(3n){transform:translateY(-1px)}
#slide-quote-5 .chat-card:after{content:'✦';position:absolute;right:12px;bottom:8px;top:auto;color:#a7cbb0;font-size:15px}
#slide-quote-5 .section-head:before{right:25px;bottom:-6px}
#slide-quote-6 .chat-card{box-shadow:0 8px 0 rgba(196,212,240,.3),0 15px 26px rgba(109,131,176,.13)}
#slide-quote-6 .chat-card:nth-child(odd){transform:translateX(-4px) rotate(-.8deg)}
#slide-quote-6 .chat-card:nth-child(even){transform:translateX(4px) rotate(.8deg)}
#slide-quote-6 .chat-card:after{content:'♡';position:absolute;top:auto;right:13px;bottom:7px;color:#dba2c3;font-size:17px}
#slide-quote-6 .section-head:before{right:26px;bottom:-7px}
#slide-quote-7 .chat-card{box-shadow:0 7px 0 rgba(243,212,195,.28),0 15px 26px rgba(167,119,90,.13)}
#slide-quote-7 .chat-card:nth-child(3n+1){transform:rotate(-.8deg)}
#slide-quote-7 .chat-card:nth-child(3n+2){transform:translateY(5px) rotate(.7deg)}
#slide-quote-7 .chat-card:nth-child(3n){transform:translateY(-3px) rotate(-.5deg)}
#slide-quote-7 .section-head:before{right:27px;bottom:-7px}
#slide-quote-8 .chat-card{box-shadow:6px 7px 0 rgba(169,146,197,.25),0 13px 23px rgba(121,97,145,.13)}
#slide-quote-8 .chat-card:nth-child(3n+1){transform:rotate(-1.4deg)}
#slide-quote-8 .chat-card:nth-child(3n+2){transform:translateY(5px) rotate(1deg)}
#slide-quote-8 .chat-card:nth-child(3n){transform:rotate(-.5deg)}
#slide-quote-8 .chat-card:before{content:'💫';position:absolute;right:10px;bottom:8px;top:auto;font-size:17px}
#slide-quote-8 .chat-card:after{content:'АХА!';position:absolute;top:7px;right:10px;font-size:8px;color:#b18ac8}
#slide-quote-8 .section-head:before{right:26px;bottom:-7px;transform:rotate(9deg) scale(1.15)}
#slide-quote-9 .chat-card{box-shadow:0 7px 0 rgba(194,222,238,.27),0 14px 25px rgba(90,139,166,.12)}
#slide-quote-9 .chat-card:nth-child(4n+1){transform:translateY(-3px)}
#slide-quote-9 .chat-card:nth-child(4n+2){transform:translateY(4px)}
#slide-quote-9 .chat-card:nth-child(4n+3){transform:translateY(-1px)}
#slide-quote-9 .chat-card:nth-child(4n){transform:translateY(5px)}
#slide-quote-9 .section-head:before{right:25px;bottom:-8px}
#slide-quote-10 .chat-card{box-shadow:0 8px 0 rgba(230,188,207,.24),0 15px 26px rgba(169,111,146,.13)}
#slide-quote-10 .chat-card:nth-child(3n+1){transform:rotate(-1deg) translateY(2px)}
#slide-quote-10 .chat-card:nth-child(3n+2){transform:rotate(1.1deg) translateY(-3px)}
#slide-quote-10 .chat-card:nth-child(3n){transform:rotate(-.3deg) translateY(4px)}
#slide-quote-10 .section-head:before{right:26px;bottom:-8px}
@media(max-width:760px){
 #slide-quote-1 .chat-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
 #slide-quote-1 .chat-card:first-child{grid-column:span 2}
 #slide-quote-1 .section-head:before,#slide-quote-2 .section-head:before,#slide-quote-3 .section-head:before,
 #slide-quote-4 .section-head:before,#slide-quote-5 .section-head:before,#slide-quote-6 .section-head:before,
 #slide-quote-7 .section-head:before,#slide-quote-8 .section-head:before,#slide-quote-9 .section-head:before,
 #slide-quote-10 .section-head:before{font-size:28px;right:10px;bottom:-4px}
 #slide-quote-1 .chat-card,#slide-quote-2 .chat-card,#slide-quote-3 .chat-card,
 #slide-quote-4 .chat-card,#slide-quote-5 .chat-card,#slide-quote-6 .chat-card,
 #slide-quote-7 .chat-card,#slide-quote-8 .chat-card,#slide-quote-9 .chat-card,
 #slide-quote-10 .chat-card{transform:none}
}
@media(max-width:420px){
 #slide-quote-1 .chat-grid{display:flex;flex-direction:row;overflow-x:auto}
 #slide-quote-1 .chat-card:first-child{grid-column:auto;flex-basis:86%}
}



/* Версия 9.0 — глобальная проверка наложений текста, эмодзи и декоративных элементов. */
/* Первый экран: знак-коллекционер находится в свободном промежутке между полароидами,
   а не поверх подписи фотографии. Убираем дублирующий декоративный знак того же размера. */
.hero-token{
  left:58%;top:52%;right:auto;bottom:auto;
  width:34px;height:32px;transform:translate(-50%,-50%);
  font-size:12px;z-index:7;
}
.hero h1{line-height:1.12}
@media(max-width:850px){
 .hero-token{left:59%;top:52%;width:30px;height:29px;font-size:10px}
 .hero h1{line-height:1.12}
}
@media(max-width:560px){
 .hero-token{left:59%;top:52%;width:29px;height:28px;font-size:10px}
}
@media(max-width:360px){
 .hero-token{left:59%;top:52%;width:27px;height:26px;font-size:9px}
}

/* Реакции на финальном слайде: у эмодзи теперь гарантированно своя колонка,
   а текстовая часть начинается только после неё. */
.feedback-option{
  grid-template-columns:minmax(42px,48px) minmax(0,1fr);
  column-gap:12px;
  min-width:0;
}
.feedback-option>span{
  width:100%;min-width:0;max-width:100%;
  display:flex;align-items:center;justify-content:center;
  line-height:1.15;font-size:25px;
}
.feedback-option b,.feedback-option small{min-width:0;overflow-wrap:anywhere;word-break:normal}
@media(max-width:760px){
 .feedback-option{grid-template-columns:minmax(30px,34px) minmax(0,1fr);column-gap:8px}
 .feedback-option>span{font-size:19px}
 .feedback-option b{font-size:10px;line-height:1.22}
 .feedback-option small{font-size:8.5px;line-height:1.22}
}
@media(max-width:420px){
 .feedback-options{grid-template-columns:repeat(2,minmax(0,1fr));gap:7px}
 .feedback-option{grid-template-columns:28px minmax(0,1fr);column-gap:6px;padding:8px 7px}
 .feedback-option>span{font-size:17px}
 .feedback-option b{font-size:9.2px;line-height:1.2}
 .feedback-option small{font-size:8px;line-height:1.2}
}
@media(max-width:360px){
 .feedback-option{grid-template-columns:25px minmax(0,1fr);column-gap:5px;padding:7px 6px}
 .feedback-option>span{font-size:16px}
 .feedback-option b{font-size:8.8px}
 .feedback-option small{font-size:7.7px}
}

/* Телефон в альбомной ориентации: цитаты становятся горизонтальной лентой,
   чтобы имя автора и дата не конкурировали за одну узкую строку. */
@media(max-width:900px) and (max-height:760px){
 /* On short screens all fixed controls move into a dedicated top toolbar row.
    This prevents navigation and the hug button from covering the slide content. */
 .slide{padding:132px 10px 24px;justify-content:flex-start}
 .quote-slide{padding:132px 9px 24px}
 .controls{top:73px;bottom:auto;left:auto;right:12px;transform:none;padding:4px 6px;gap:5px;border-radius:16px}
 .control-btn{width:34px;height:32px;border-radius:11px;font-size:16px}
 .control-btn.primary{padding:0 10px;font-size:10px}
 .hug-fab{top:73px;bottom:auto;left:12px;width:42px;height:42px;min-height:42px;padding:4px;justify-content:center;gap:0;border-radius:14px}
 .hug-fab>span:first-child{width:32px;height:32px;font-size:18px}
 .hug-fab-text,.hug-fab i{display:none}
 .hug-fab:before{inset:-3px;border-radius:17px}
 .dots{display:none}
 .quote-slide .slide-inner{width:100%;padding:8px 10px 7px;border-radius:17px}
 .quote-topline{display:none}
 .quote-chapter-tag,.quote-count{font-size:7px;padding:4px 6px;letter-spacing:0}
 .quote-inner .section-head{margin-bottom:4px}
 .quote-inner .section-head .section-kicker{display:none}
 .quote-inner .section-head .section-kicker{font-size:7px;padding:3px 7px;margin-bottom:3px}
 .quote-inner .section-head h2{font-size:clamp(20px,3.8vw,25px);line-height:1.06;margin:0 0 3px}
 .quote-inner .section-head p{font-size:8.5px;line-height:1.2;margin:0}
 .quote-slide .chat-grid{
   display:flex;flex-direction:row;gap:7px;max-width:none;
   overflow-x:auto;overflow-y:hidden;padding:3px 4px 7px;
   scroll-snap-type:x mandatory;scrollbar-width:thin;overscroll-behavior-x:contain;
 }
 .quote-slide .chat-card{
   flex:0 0 72%;width:72%;min-width:0;min-height:88px;
   padding:6px 8px 5px;border-radius:13px;scroll-snap-align:start;transform:none;
 }
 .quote-slide .chat-head{gap:5px;margin:0 0 4px;padding-right:2px;align-items:center}
 .quote-slide .quote-author{gap:5px}
 .quote-slide .quote-avatar{width:22px;height:22px;flex:0 0 22px;border-radius:7px;font-size:11px}
 .quote-slide .chat-head b{font-size:8.5px;line-height:1.15}
 .quote-slide .chat-head .quote-date{font-size:7px;line-height:1.12;white-space:normal;text-align:right;max-width:49%;overflow-wrap:anywhere}
 .quote-slide .chat-text{font-size:9.5px;line-height:1.2;padding:0 2px 3px;overflow-wrap:anywhere}
 .quote-slide .chat-card-foot{font-size:6px;letter-spacing:.04em;gap:4px;padding-top:4px}
 .quote-slide .chat-spark{font-size:10px}
 .quote-save{font-size:6.4px;padding:3px 5px;margin-top:2px}
 .quote-swipe-hint{font-size:7px;margin:0 3px 2px;text-align:right}
 .quote-bottomline{display:flex;flex-wrap:wrap;justify-content:flex-start;gap:4px;margin-top:4px;padding:4px 6px;border-radius:9px;font-size:6.5px;line-height:1.15}
 .quote-bottomline:before{font-size:10px;margin-right:1px}
 .quote-bottomline .btn{font-size:7px;padding:4px 6px;line-height:1.15}
 .quote-slide .slide-inner:before{font-size:18px!important;right:9px!important;top:5px!important}
 .quote-slide .slide-inner:after{font-size:5.5px!important;left:8px!important;right:8px!important;bottom:4px!important;letter-spacing:.05em}
 .feedback-inner{padding:10px 12px;border-radius:18px}
 .feedback-decoration{font-size:23px;margin-bottom:2px}
 .feedback-inner .section-kicker{font-size:7px;padding:4px 7px;margin-bottom:5px}
 .feedback-inner h2{font-size:clamp(22px,4vw,27px);line-height:1.08;margin-bottom:5px}
 .feedback-lead{font-size:9px;line-height:1.3;margin-bottom:8px}
 .feedback-options{gap:6px}
 .feedback-option{padding:7px 8px;grid-template-columns:30px minmax(0,1fr);column-gap:7px;border-radius:11px}
 .feedback-option>span{font-size:17px}
 .feedback-option b{font-size:9px;line-height:1.18}
 .feedback-option small{font-size:7.5px;line-height:1.18;margin-top:2px}
 .feedback-promise{font-size:8px;line-height:1.25;margin-top:7px}
 .feedback-promise strong{font-size:9px;margin-top:2px}
 .feedback-extra-actions{gap:4px;margin-top:6px}
 .feedback-extra-actions .btn{font-size:7px;padding:5px 7px}
 .feedback-replay{font-size:7.5px;padding:6px 9px;margin-top:5px}
}



/* Финальная защита от наложения интерфейса на текст в коротких окнах.
   Верхняя панель, навигация и обнимашка занимают отдельные полосы; контент начинается ниже. */
@media (max-width:900px) and (max-height:760px){
 body .deck > .slide{padding:132px 10px 24px!important;justify-content:flex-start!important}
 body .deck > .slide.quote-slide{padding:132px 9px 24px!important}
 body .deck > .slide#slide-transition{padding-top:132px!important;padding-bottom:24px!important}
 body .deck > .slide.calls-slide{padding-top:132px!important;padding-bottom:24px!important}
 body .deck > .slide.smile-slide{padding-top:132px!important;padding-bottom:24px!important}
 body .deck > .slide.adventure-slide{padding-top:132px!important;padding-bottom:24px!important}
 .controls{top:73px!important;bottom:auto!important;left:auto!important;right:12px!important;transform:none!important;padding:4px 6px!important;gap:5px!important;border-radius:16px!important}
 .control-btn{width:34px!important;height:32px!important;border-radius:11px!important;font-size:16px!important;flex:0 0 34px!important}
 .control-btn.primary{width:auto!important;min-width:64px!important;flex:0 0 auto!important;white-space:nowrap!important;padding:0 9px!important;font-size:10px!important}
 .hug-fab{top:73px!important;bottom:auto!important;left:12px!important;width:42px!important;height:42px!important;min-height:42px!important;padding:4px!important;justify-content:center!important;gap:0!important;border-radius:14px!important}
 .hug-fab>span:first-child{width:32px!important;height:32px!important;font-size:18px!important}
 .hug-fab-text,.hug-fab i{display:none!important}
 .hug-fab:before{inset:-3px!important;border-radius:17px!important}
 .dots{display:none!important}
}
@media (min-width:901px) and (max-height:920px){
 body .deck > .slide{padding:126px 28px 28px!important;justify-content:flex-start!important}
 body .deck > .slide.quote-slide{padding:126px 28px 28px!important}
 body .deck > .slide#slide-transition{padding-top:126px!important;padding-bottom:28px!important}
 body .deck > .slide.calls-slide{padding-top:126px!important;padding-bottom:28px!important}
 body .deck > .slide.smile-slide{padding-top:126px!important;padding-bottom:28px!important}
 body .deck > .slide.adventure-slide{padding-top:126px!important;padding-bottom:28px!important}
 .controls{top:73px!important;bottom:auto!important;left:auto!important;right:18px!important;transform:none!important;padding:4px 7px!important;gap:6px!important}
 .control-btn{width:36px!important;height:36px!important;flex:0 0 36px!important}
 .control-btn.primary{width:auto!important;min-width:78px!important;flex:0 0 auto!important;white-space:nowrap!important;padding:0 12px!important;font-size:11px!important}
 .hug-fab{top:73px!important;bottom:auto!important;left:18px!important}
 .dots{display:none!important}
}
body:has(#slide-5.is-active) .dots,
body:has(.quote-slide.is-active) .dots{display:none!important}

</style>
</head>
<body>
<div id="progress"><span></span></div>
<div class="topbar">
  <div class="brand" id="brandLogo"><span class="brand-mark">🚤🤙</span><span>НА СВЯЗИ<small>🚤 HONDA × СВЯЗЬ 🤙</small></span></div>
  <div class="top-actions"><div class="counter" id="counter">01 / __SLIDE_COUNT__</div><button class="quest-toggle" id="questToggle" aria-label="Открыть маленькие задания">🎀 <b><span id="questCount">0</span>/10</b></button><button class="top-btn" id="menuToggle" aria-label="Открыть главы">☰</button><button class="top-btn" id="soundToggle" aria-label="Звуковые эффекты">♫</button></div>
</div>
<nav class="menu-panel" id="menuPanel" aria-label="Все главы">__MENU_ITEMS__</nav>
<aside class="quest-panel" id="questPanel" aria-label="Маленькие задания">
 <div class="quest-panel-head"><div><span>НАШЕ МАЛЕНЬКОЕ ПРИКЛЮЧЕНИЕ</span><h3>Собери историю 🤙❤️</h3></div><button id="questClose" aria-label="Закрыть задания">×</button></div>
 <p class="quest-intro">По дороге спрятаны маленькие задания. Выполняй их в своём темпе — и в конце откроется особая записка от 🚤 Honda.</p>
 <div class="quest-progress"><span id="questBar"></span></div>
 <div class="quest-progress-label"><span id="questProgressText">Выполнено 0 из 10</span><span>🤙❤️</span></div>
 <div class="quest-list">
  <button class="quest-item" data-quest-jump="slide-4" data-task="photos"><span class="quest-icon">📸</span><span><b>Собери три кадра</b><small>Открой три разные фотографии Дианы</small></span><i>○</i></button>
  <button class="quest-item" data-quest-jump="slide-quote-1" data-task="quote"><span class="quest-icon">💬</span><span><b>Сохрани любимые слова</b><small>Добавь в копилку одну настоящую фразу</small></span><i>○</i></button>
  <button class="quest-item" data-quest-jump="slide-quiz" data-task="quiz"><span class="quest-icon">🧩</span><span><b>Вспомни нашу историю</b><small>Пройди маленькую викторину</small></span><i>○</i></button>
  <button class="quest-item" data-quest-jump="slide-secret" data-task="signals"><span class="quest-icon">🤙❤️</span><span><b>Найди пять знаков связи</b><small>Некоторые спрятаны в других главах</small></span><i>○</i></button>
  <button class="quest-item" data-quest-jump="slide-letter" data-task="letter"><span class="quest-icon">💌</span><span><b>Открой письмо от 🚤 Honda</b><small>Внутри — кое-что очень личное</small></span><i>○</i></button>
  <button class="quest-item" data-quest-jump="slide-quote-1" data-task="note"><span class="quest-icon">✉️</span><span><b>Получи случайную записку</b><small>Открой одну настоящую фразу из чата Telegram</small></span><i>○</i></button>
  <button class="quest-item" data-quest-jump="slide-5" data-task="flame"><span class="quest-icon">🔥</span><span><b>Подпитай огонёк</b><small>Добавь пять искорок в маленькую игру</small></span><i>○</i></button>
  <button class="quest-item" data-quest-jump="slide-future" data-task="capsule"><span class="quest-icon">🎀</span><span><b>Открой капсулу будущего</b><small>Достань пожелание для вашей дружбы</small></span><i>○</i></button>
  <button class="quest-item" data-quest-jump="slide-feedback" data-task="bouquet"><span class="quest-icon">💐</span><span><b>Подари Диане букет</b><small>Отправь ей виртуальные цветы</small></span><i>○</i></button>
  <button class="quest-item" data-quest-jump="slide-3" data-task="cheer"><span class="quest-icon">🙌</span><span><b>Передай три приветствия</b><small>Нажми «Дай пять!» три раза</small></span><i>○</i></button>
 </div>
 <div class="quest-reward" id="questReward" hidden><div class="quest-reward-icon">🎁</div><b>Ты собрала всю нашу историю!</b><p>Все маленькие задания выполнены. Для тебя открыта капсула с самым главным напоминанием: наша дружба продолжается и никогда не закончится. 🤙❤️</p><button class="btn small" id="openRewardCapsule">Открыть секретное пожелание 🤙❤️</button></div>
</aside>
<main class="deck" id="deck">
<section class="slide" id="slide-0" data-title="Добро пожаловать">
 <div class="slide-inner hero hero-grid">
  <div>
   <span class="eyebrow">🚤 🤙 ИСТОРИЯ НАЧАЛАСЬ 01.09.2026</span>
   <h1>История нашей дружбы, <em>которая никогда не закончится</em></h1>
   <p class="hero-sub">🚤 Honda × Связь 🤙</p>
   <p class="hero-copy">У нас с тобой получилась целая история: от первых вопросов про пары до ночных созвонов, милых TikTok, заботы и вашего фирменного «Связь 🤙». И эта история продолжается.</p>
   <button class="btn" id="startStory">Начать наше путешествие 🤙</button>
   <p class="hero-note">Листай стрелками, клавишами или свайпом. Впереди — ваша история. 🤙</p>
  </div>
  <div class="hero-photos"><div class="hero-blob"></div>
   <div class="polaroid one"><img src="/media/photos/__HERO1__" alt="Фотография Дианы"><span>маленькое воспоминание ♡</span></div>
   <div class="polaroid two"><img src="/media/photos/__HERO2__" alt="Фотография Дианы"><span>Диана 🎀</span></div>
   <div class="polaroid three"><img src="/media/photos/__HERO3__" alt="Фотография Дианы"><span>и пусть их будет больше</span></div>
   <span class="sticker a">🎀</span><button class="hidden-token hero-token" data-collect="4" aria-label="Найти тайный знак">🤙❤️</button>
  </div>
 </div>
</section>
<section class="slide" id="slide-1" data-title="Как всё начиналось">
 <div class="slide-inner"><div class="section-head"><div class="section-kicker">Глава первая · начало истории</div><h2>С чего всё началось? 🌷</h2><p>Ваша история началась 1 сентября 2026 года. А ниже — несколько отметок из той части переписки, которая сохранилась в чате Telegram.</p></div><div class="timeline-row">__TIMELINE_HTML__</div><div class="timeline-swipe-hint" aria-hidden="true">Проведи в сторону, чтобы увидеть следующие этапы →</div><div class="slide-footnote">Дата начала дружбы — по твоим словам. Даты сообщений — из чата Telegram.</div></div>
</section>
<section class="slide" id="slide-transition" data-title="От деловых вопросов к дружбе">
 <div class="slide-inner transition-inner">
  <div class="section-head"><div class="section-kicker">Глава между началом и близостью</div><h2>Как деловое общение стало дружбой 🤙</h2><p>Это происходило постепенно, а не в один конкретный день. В начале чата были аудитории, пары и задания. К концу октября всё чаще появлялись личные разговоры, забота, шутки и желание просто поболтать.</p></div>
  <article class="first-message-card">
   <div class="first-message-label">Самое первое сообщение в чате Telegram</div>
   <div class="chat-head"><b>🤙 Связь · Диана</b><span>09.09.2026 · 08:06</span></div>
   <div class="first-message-text">«Доброе утречко! Глеб, а где находится аудитория кн. 2-314? 😅 Как добраться на пару по астрономии? 🥺»</div>
   <div class="first-reply"><b>Ответ 🚤 Honda · 08:08</b><br>«Доброе. Идите в наш кабинет, как обычно»</div>
   <div class="first-message-note">Это первое сообщение в доступной переписке. Вы познакомились раньше — 1 сентября 2026 года.</div>
  </article>
  <div class="transition-grid">
   <article class="transition-card"><div class="transition-date">27 ОКТЯБРЯ 2026</div><div class="transition-emoji">🧣</div><h3>Забота в обычном разговоре</h3><blockquote>«О, это хорошо. Только теплее одевайся, там холодно»</blockquote><p>Разговор уже не только об учёбе: появляется внимание к тому, как проходит день и как ты себя чувствуешь.</p></article>
   <article class="transition-card"><div class="transition-date">29 ОКТЯБРЯ 2026</div><div class="transition-emoji">🐰</div><h3>«Свои зайцы»</h3><blockquote>«Ахахп, рада видеть своих зайцев)»</blockquote><p>В переписке становится больше личных фото, шуток, TikTok и ощущения, что вы уже свои люди.</p></article>
   <article class="transition-card"><div class="transition-date">02 НОЯБРЯ 2026 · 00:09</div><div class="transition-emoji">🌙</div><h3>Разговоры после полуночи</h3><blockquote>«Спишь?» — «Нет» — «Пора вообще-то»</blockquote><p>За вопросом про сериал начинается длинный ночной разговор, который продолжается до пожеланий спокойной ночи.</p></article>
  </div>
  <div class="transition-swipe-hint" aria-hidden="true">Проведи в сторону, чтобы увидеть остальные моменты →</div>
  <div class="transition-conclusion"><span class="transition-sign">🚤🤙❤️</span><div><b>А к 29 ноября это уже звучит совсем ясно</b><p>«Ты мне интересна как человек как друг я за тебя по-дружески переживаю и хочу чтобы у тебя все было хорошо» — слова 🚤 Honda из вашего чата. По переписке особенно заметен постепенный переход к близкой дружбе в конце октября и начале ноября.</p></div></div>
 </div>
</section>
<section class="slide" id="slide-2" data-title="Ваша дружба в цифрах">
 <div class="slide-inner"><div class="section-head"><div class="section-kicker">Глава вторая · итоги дружбы</div><h2>Маленькие цифры большой истории 💌</h2><p>За каждой цифрой — разговор, привычка или маленькая деталь, которую хочется сохранить.</p></div>
 <div class="stats-grid">
  <article class="stat-card"><div class="stat-icon">💬</div><div class="stat-number" data-count="1690">0</div><div class="stat-label">Сообщений в чате Telegram</div><div class="stat-note">Всего элементов переписки</div></article>
  <article class="stat-card"><div class="stat-icon">✍️</div><div class="stat-number" data-count="1383">0</div><div class="stat-label">Сообщений с текстом</div><div class="stat-note">Текстовые сообщения в сохранённой переписке</div></article>
  <article class="stat-card"><div class="stat-icon">🌙</div><div class="stat-number" data-count="13">0</div><div class="stat-label">Ссылок Google Meet</div><div class="stat-note">Следы ваших созвонов</div></article>
  <article class="stat-card"><div class="stat-icon">🤙</div><div class="stat-number" data-count="58">0</div><div class="stat-label">Упоминаний слова «связь»</div><div class="stat-note">В текстовых сообщениях</div></article>
  <article class="stat-card"><div class="stat-icon">🔥</div><div class="stat-number" data-count="44">0</div><div class="stat-label">Дня огонька</div><div class="stat-note">На скриншоте от 1 декабря</div></article>
  <article class="stat-card"><div class="stat-icon">🎬</div><div class="stat-number" data-count="10">0</div><div class="stat-label">Видео в подборке</div><div class="stat-note">Ваши TikTok-видео в этом проекте</div></article>
  <article class="stat-card"><div class="stat-icon">🎙️</div><div class="stat-number" data-count="98">0</div><div class="stat-label">Голосовых сообщений</div><div class="stat-note">Счётчик профиля на присланном скриншоте</div></article>
 </div><div class="stats-foot">Сохранённая переписка охватывает 9 сентября — 1 декабря 2026 года. День знакомства 1 сентября указан по твоим словам. 98 голосовых — счётчик профиля на скриншоте; остальные цифры взяты из чата Telegram и отдельных подборок. Счётчики относятся к разным источникам и не складываются.</div></div>
</section>
<section class="slide" id="slide-3" data-title="Ночные разговоры">
 <div class="slide-inner"><div class="section-head"><div class="section-kicker">Глава третья · пока все спят</div><h2>«Ещё пять минут?» 🌙</h2><p>Вы любите ночные созвоны в Google Meet. Иногда именно такие разговоры делают обычный день чуточку теплее.</p></div>
 <div class="night-scene"><div><h3>Пока весь мир спит, вы всё ещё на связи</h3><p>В чате Telegram нашлось 13 ссылок Google Meet. Мы не показываем сами приглашения, чтобы случайно не раскрывать личные ссылки, — но оставляем здесь маленькое посвящение вашим ночным разговорам.</p><p>Пусть впереди будет ещё много вечеров, когда можно сказать: «Ну что, на созвоне?»</p><div class="night-actions"><button class="btn small" id="connectionBtn">Проверить связь 🤙❤️</button><button class="btn soft small" id="hugButton">Отправить виртуальную обнимашку 🧸</button><button class="btn soft small" id="highFiveBtn">Дай пять! 🤙❤️ <span class="high-five-count" id="highFiveCount">0/3</span></button></div></div><div class="night-widget"><span class="moon">🌙</span><div class="stars">✦ ✧ ✦</div><strong>13 разговорных ниточек</strong><small>ссылок Google Meet в чате Telegram</small><button class="btn soft small" id="nightMode">Включить ночную атмосферу ✦</button><div class="cute-mini-note">И ещё одна обнимашка на всякий случай 🧸</div></div></div></div>
</section>
__CALLS_MAP_SLIDE__
__SMILE_SLIDE__
__ADVENTURES_SLIDE__
<section class="slide" id="slide-4" data-title="Фотоальбом Дианы">
 <div class="slide-inner"><div class="section-head"><div class="section-kicker">Глава четвёртая · альбом воспоминаний</div><h2>Диана в кадре 📸</h2><p>21 фотография Дианы из присланных материалов. Листай альбом, открывай снимки и сохраняй любимые в свою маленькую копилку.</p></div><div class="gallery-actions"><button class="btn small" id="randomPhoto">Покажи случайный кадр 🎀</button><span class="favorite-counter" id="favoriteCount">Любимые кадры: 0 🤙❤️</span><button class="hidden-token gallery-token" data-collect="5" aria-label="Найти тайный знак">🤙❤️</button></div><div class="carousel-shell"><div class="carousel-track" id="photoTrack">__PHOTO_CARDS__</div><div class="carousel-controls"><button data-scroll="photoTrack" data-dir="-1" aria-label="Предыдущие фотографии">‹</button><button data-scroll="photoTrack" data-dir="1" aria-label="Следующие фотографии">›</button></div></div><div class="slide-footnote">В альбоме уже 21 фотография Дианы — и место для новых воспоминаний всегда найдётся! 🤙❤️</div></div>
</section>
<section class="slide" id="slide-5" data-title="Наш TikTok-мир">
 <div class="slide-inner"><div class="section-head"><div class="section-kicker">Глава пятая · ваша лента милоты</div><h2>Отправил, потому что вспомнил о тебе 🎬</h2><p>Ваши ролики, которыми хотелось поделиться. Нажми на карточку, чтобы посмотреть видео прямо здесь.</p></div><div class="carousel-shell"><div class="carousel-track" id="videoTrack">__VIDEO_CARDS__</div><div class="carousel-controls"><button data-scroll="videoTrack" data-dir="-1" aria-label="Предыдущие видео">‹</button><button data-scroll="videoTrack" data-dir="1" aria-label="Следующие видео">›</button></div></div><div class="slide-footnote">🔥 Огонёк на присланном скриншоте — 44 дня. И пусть он горит дальше!</div>
  <div class="flame-game" id="flameGame"><div class="flame-game-top"><div class="flame-game-emoji" id="flameEmoji">🔥</div><div><b>Подпитай ваш огонёк теплом</b><small>Пять нажатий — и откроется маленький сюрприз. Это игровая традиция сайта, а не изменение реального счётчика TikTok.</small></div></div><div class="flame-meter"><span id="flameMeter"></span></div><div class="flame-game-bottom"><span id="flameCount">0 из 5 искорок</span><button class="btn small" id="feedFlame">Добавить искорку 🤙❤️</button></div><div class="flame-message" id="flameMessage" aria-live="polite">Давай сохраним это тепло ещё надолго!</div></div>
 </div>
</section>
__QUOTE_SLIDES__
<section class="slide" id="slide-achievements" data-title="Ваши достижения">
 <div class="slide-inner"><div class="section-head"><div class="section-kicker">Маленькие победы</div><h2>Ваши достижения 🏆</h2><p>Нажми на значок, чтобы открыть его историю. Это не соревнование — просто маленькие поводы улыбнуться.</p></div><div class="achievement-grid">__ACHIEVEMENTS_HTML__</div><div class="slide-footnote">И впереди ещё много достижений, о которых пока даже не знаем. ♡</div></div>
</section>
<section class="slide" id="slide-quiz" data-title="Проверка памяти">
 <div class="slide-inner"><div class="section-head"><div class="section-kicker">Небольшая игра</div><h2>Ну-ка, проверим память! 🎀</h2><p>Несколько вопросов про вашу историю. Здесь нет экзамена — только приятные воспоминания.</p></div><div class="game-box" id="friendGame"><div class="game-step" id="gameStep">ВОПРОС 1 ИЗ 4</div><div class="game-question" id="gameQuestion"></div><div class="answers" id="gameAnswers"></div><div class="game-feedback" id="gameFeedback"></div><button class="btn small" id="gameNext" hidden>Следующий вопрос →</button><div class="game-dots" id="gameDots"></div></div></div>
</section>
<section class="slide" id="slide-secret" data-title="Секретные знаки связи">
 <div class="slide-inner"><div class="section-head"><div class="section-kicker">Маленький секрет</div><h2>Тут кое-что спрятано... 🤙</h2><p>Найди три знака здесь — а ещё два спрятаны в других главах. Всего их пять! Нажимай на каждый, чтобы собрать всю коллекцию.</p></div><div class="secret-box"><div class="secret-hearts"><button class="secret-heart" data-collect="1">🤙❤️</button><button class="secret-heart" data-collect="2">🤙❤️</button><button class="secret-heart" data-collect="3">🤙❤️</button></div><div class="secret-result" id="secretResult">Найдено: 0 из 5 🤙❤️</div><p class="secret-hint">Когда все три знака найдутся, откроется маленькое напоминание: ваша дружба продолжается и никогда не закончится.</p></div></div>
</section>
<section class="slide" id="slide-letter" data-title="Письмо для Дианы">
 <div class="slide-inner letter-area"><div class="section-head"><div class="section-kicker">От 🚤 Honda для Связи 🤙</div><h2>Кажется, для тебя здесь кое-что оставили 💌</h2><p>Нажми на конверт. Внутри — письмо, которое можно будет перечитать.</p></div><div class="envelope" id="envelope"><div class="envelope-back"></div><div class="envelope-flap"></div><div class="envelope-heart">🤙❤️</div></div><button class="btn" id="openLetter">Открыть письмо 🤙</button><div class="letter-content" id="letterContent">Диана, привет, Связь 🤙

Если ты открыла это письмо, значит, ты дошла до самой личной части нашей маленькой истории. И мне хочется не просто подвести итоги, а по-настоящему сказать тебе спасибо.

1 сентября 2026 года мы познакомились. Сначала в общении было много обычных дел: пары, аудитории, расписание, учёба и вопросы, которые нужно было решить. А потом как-то постепенно к этому добавились разговоры не только по делу — о том, как прошёл день, что интересного случилось, что рассмешило или о чём захотелось рассказать.

Мне очень дороги наши маленькие традиции: ночные созвоны в Google Meet, TikTok, которыми мы делимся просто потому, что вспомнили друг о друге, огонёк, наши смешные фразы и короткое, но уже такое родное «Всё, давай связь». Даже обычное «доброе утречко» или «сладких снов» может сделать день чуточку теплее.

Я ценю, что с тобой можно и посмеяться над какой-нибудь ерундой, и поговорить о чём-то важном. Мне интересно, как у тебя дела, что тебя радует, что волнует и чем ты живёшь. Я правда хочу быть человеком, который может выслушать тебя и поддержать, когда это нужно. Ты мне интересна как человек и как друг — и я очень рад, что наше общение стало такой дружбой.

Спасибо тебе за доверие, за заботу, за юмор, за все сообщения, голосовые, фотографии, видео и за те разговоры, которые иногда незаметно продолжаются дольше, чем планировалось. Спасибо за то, что в моей жизни появилась такая Связь 🤙

И самое главное: пожалуйста, не воспринимай эту презентацию как завершение истории. Мы не ставим точку и не прощаемся. Это не последняя глава — это просто тёплая остановка, чтобы оглянуться и улыбнуться тому, сколько всего уже случилось. Впереди ещё много дней, переписок, созвонов, шуток, поддержки и новых воспоминаний.

Я очень хочу, чтобы наша дружба продолжалась долгие-долгие годы и никогда не закончилась. Пусть у нас всегда будет возможность написать друг другу простое «Связь», созвониться, поделиться новостью или просто спросить: «Как ты?» А дальше — продолжать нашу историю, глава за главой.

Обнимаю 🚤

<span class="sign">Твой Honda 🚤</span></div></div>
</section>
<section class="slide" id="slide-future" data-title="Продолжение следует">
 <div class="slide-inner future"><div class="section-kicker">И это совсем не конец</div><span class="infinity">∞</span><h2>Наша история не заканчивается. Она только продолжается...</h2><p>Сегодня, завтра и через много-много лет. Пусть впереди будет ещё больше разговоров, встреч, смеха, ночных созвонов и моментов, которые захочется сохранить.</p><div class="eyebrow">🚤 HONDA × СВЯЗЬ 🤙 · ВСЕГДА НА СВЯЗИ</div><div class="footer-brand">Наша дружба продолжается и никогда не закончится.</div><div class="future-actions"><button class="btn" id="openCapsule">Открыть капсулу будущих воспоминаний 🎀</button><button class="btn soft" id="restartStory">Начать путешествие ещё раз 🤙❤️</button></div></div>
</section>
<section class="slide feedback-slide" id="slide-feedback" data-title="Как тебе?"><div class="slide-inner feedback-inner">
 <div class="feedback-decoration">🤙❤️</div>
 <div class="section-kicker">Теперь твоя очередь · маленький вопрос от 🚤 Honda</div>
 <h2>Диана, как тебе наша история?</h2>
 <p class="feedback-lead">Я очень хочу узнать, какие чувства у тебя остались после этого путешествия по нашим воспоминаниям.</p>
 <div class="feedback-options" role="group" aria-label="Выбери свою реакцию">
  <button class="feedback-option" data-reaction="moved"><span>🥹</span><b>Я растрогалась</b><small>Получилось очень душевно</small></button>
  <button class="feedback-option" data-reaction="smile"><span>🤙</span><b>Я улыбаюсь</b><small>Столько милых моментов!</small></button>
  <button class="feedback-option" data-reaction="liked"><span>🎀</span><b>Мне очень понравилось</b><small>Хочу сохранить эту историю</small></button>
  <button class="feedback-option" data-reaction="again"><span>✨</span><b>Хочу пересмотреть ещё раз</b><small>Давай снова с самого начала</small></button>
 </div>
 <div class="feedback-response" id="feedbackResponse" aria-live="polite" hidden></div>
 <div class="feedback-promise">И что бы ты ни выбрала, помни: это не прощание и не конец. <strong>Наша дружба продолжается и никогда не закончится.</strong> 🤙❤️</div>
 <div class="feedback-extra-actions"><button class="btn soft small" id="flowerGift">Подарить Диане маленький букет 🌷</button><button class="btn soft small" id="memoryFromEnd">Ещё одна записка ✉️</button></div><button class="btn feedback-replay" id="feedbackReplay">Пересмотреть нашу историю 🤙❤️</button>
 </div></section>
</main>
<div class="dots" id="dots" aria-label="Переход между слайдами"></div>
<div class="controls"><button class="control-btn" id="prevSlide" aria-label="Предыдущий слайд">‹</button><button class="control-btn primary" id="nextSlide">Далее 🤙</button></div>
<button class="hug-fab" id="hugAnywhere" type="button" title="Виртуальная обнимашка от Honda" aria-label="Получить виртуальную обнимашку от Honda"><span aria-hidden="true">🧸</span><span class="hug-fab-text">Обнимашка от Honda</span><i aria-hidden="true">♡</i></button>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<div class="memory-modal" id="memoryModal" aria-hidden="true"><div class="memory-note"><button class="memory-close" id="memoryClose" aria-label="Закрыть записку">×</button><div class="memory-note-stamp">✉️</div><div class="memory-note-kicker">МАЛЕНЬКАЯ ЗАПИСКА ИЗ ВАШЕЙ ИСТОРИИ</div><div class="memory-note-author" id="memoryAuthor">🚤 Honda · Глеб</div><blockquote id="memoryText"></blockquote><div class="memory-note-meta" id="memoryMeta"></div><div class="memory-note-actions"><button class="btn small" id="memoryAgain">Ещё одну записку 🤙❤️</button><button class="btn soft small" id="memorySave">Сохранить в копилку</button></div></div></div>
<div class="capsule-modal" id="capsuleModal" aria-hidden="true"><div class="capsule-card"><button class="capsule-close" id="capsuleClose" aria-label="Закрыть капсулу">×</button><div class="capsule-art">🎀 ✨ 🤙❤️</div><div class="capsule-kicker">МАЛЕНЬКОЕ ПОЖЕЛАНИЕ ИЗ БУДУЩЕГО</div><h3 id="capsuleTitle">Капсула будущих воспоминаний</h3><p id="capsuleText">Пусть впереди будет ещё много поводов улыбаться.</p><div class="capsule-actions"><button class="btn small" id="capsuleAgain">Достать ещё одно пожелание 🤙❤️</button><button class="btn soft small" id="capsuleClose2">Закрыть капсулу</button></div></div></div>
<div class="smile-modal" id="smileModal" aria-hidden="true"><section class="smile-note" role="dialog" aria-modal="true" aria-labelledby="smileModalTitle"><button class="smile-close" id="smileClose" type="button" aria-label="Закрыть сюрприз">×</button><div class="smile-modal-stamp" id="smileStamp">💗</div><div class="smile-modal-kicker" id="smileKicker">МАЛЕНЬКИЙ СЮРПРИЗ ОТ HONDA</div><h3 id="smileModalTitle">Для твоей улыбки</h3><div class="smile-modal-content" id="smileContent" aria-live="polite"></div><div class="smile-modal-actions"><button class="btn small" id="smileAgain" type="button">Ещё одну улыбку ✨</button><button class="btn soft small" id="smileSave" type="button">Сохранить в копилку ♡</button></div></section></div>
<div class="modal" id="photoModal" aria-hidden="true"><div class="modal-box"><button class="modal-close" data-close="photo">×</button><img id="largePhoto" src="" alt="Увеличенная фотография Дианы"><div class="modal-caption" id="photoCaption"></div><div class="photo-modal-actions"><button class="btn soft small" id="photoFavorite">Добавить в любимое 🤙❤️</button><button class="modal-arrow" id="photoPrev">‹</button><button class="modal-arrow" id="photoNext">›</button></div></div></div>
<div class="modal" id="videoModal" aria-hidden="true"><div class="modal-box"><button class="modal-close" data-close="video">×</button><video id="largeVideo" controls playsinline></video><div class="modal-caption" id="videoTitle"></div></div></div>
<script>
const PHOTOS=__PHOTOS_JSON__, VIDEOS=__VIDEOS_JSON__, QUOTE_GROUPS=__QUOTES_JSON__;
const $=s=>document.querySelector(s), $$=(s,r=document)=>Array.from(r.querySelectorAll(s));
const deck=$('#deck'), slides=$$('.slide'), total=slides.length;let active=0, soundOn=false, heartCount=0, photoIndex=0, collected=new Set(), viewedPhotos=new Set(), favoritePhotos=new Set();
try{JSON.parse(localStorage.getItem('na-svyazi-signals-v6')||'[]').forEach(v=>collected.add(String(v)))}catch(e){}
const questTasks=['photos','quote','quiz','signals','letter','note','flame','capsule','bouquet','cheer'];const questState={photos:false,quote:false,quiz:false,signals:false,letter:false,note:false,flame:false,capsule:false,bouquet:false,cheer:false};
try{const saved=JSON.parse(localStorage.getItem('na-svyazi-quests-v7')||localStorage.getItem('na-svyazi-quests-v6')||'{}');questTasks.forEach(k=>questState[k]=!!saved[k])}catch(e){}
function saveQuestState(){try{localStorage.setItem('na-svyazi-quests-v7',JSON.stringify(questState))}catch(e){}}
function completeQuest(key){if(!questTasks.includes(key)||questState[key])return;questState[key]=true;saveQuestState();updateQuests();toast('Задание выполнено! '+({photos:'Фотоальбом пополнился любимыми кадрами 📸',quote:'Фраза сохранена в копилку 💬',quiz:'Ты прошла викторину 🧩',signals:'Собраны все знаки связи 🤙❤️',letter:'Письмо открыто 💌',note:'Случайная записка найдена ✉️',flame:'Огонёк получил пять новых искорок 🔥',capsule:'Капсула будущего открыта 🎀',bouquet:'Букет для Дианы уже отправлен 🌷',cheer:'Три приветствия доставлены 🤙❤️'}[key]||'Маленькое достижение!'))}
function updateQuests(){const done=questTasks.filter(k=>questState[k]).length;const count=$('#questCount');if(count)count.textContent=done;const bar=$('#questBar');if(bar)bar.style.width=(done/questTasks.length*100)+'%';const label=$('#questProgressText');if(label)label.textContent='Выполнено '+done+' из '+questTasks.length;$$('.quest-item').forEach(b=>{const ok=!!questState[b.dataset.task];b.classList.toggle('done',ok);const mark=b.querySelector('i');if(mark)mark.textContent=ok?'✓':'○'});const reward=$('#questReward');if(reward)reward.hidden=done!==questTasks.length;}
updateQuests();
if(collected.size>=5&&!questState.signals){questState.signals=true;saveQuestState();updateQuests()}
function toast(t){const el=$('#toast');el.textContent=t;el.classList.add('show');clearTimeout(toast.timer);toast.timer=setTimeout(()=>el.classList.remove('show'),2300)}
function popSignals(x=innerWidth*.5,y=innerHeight*.5,count=8,flowerMode=false){const motifs=flowerMode?['🌷','🌸','🌼','🎀','✨','🤙❤️']:['🤙❤️','✨','🎀','🧸','🌷','🐰','🌸','🍓','🫧'];for(let i=0;i<count;i++){const h=document.createElement('span');h.className='heart-pop';h.textContent=motifs[Math.floor(Math.random()*motifs.length)];h.style.left=(x+(Math.random()*44-22))+'px';h.style.top=(y+(Math.random()*24-12))+'px';h.style.setProperty('--dx',(Math.random()*110-55)+'px');document.body.appendChild(h);setTimeout(()=>h.remove(),1000)}}
function chime(){if(!soundOn)return;try{const ctx=new(window.AudioContext||window.webkitAudioContext)(),o=ctx.createOscillator(),g=ctx.createGain();o.type='sine';o.frequency.value=660;g.gain.setValueAtTime(.035,ctx.currentTime);g.gain.exponentialRampToValueAtTime(.001,ctx.currentTime+.2);o.connect(g);g.connect(ctx.destination);o.start();o.stop(ctx.currentTime+.21);o.onended=()=>ctx.close()}catch(e){}}
function sendHugFrom(target){const rect=target&&target.getBoundingClientRect?target.getBoundingClientRect():null;const x=rect?rect.left+rect.width/2:innerWidth*.5;const y=rect?rect.top+rect.height/2:innerHeight*.55;const motifs=['🧸','💗','💕','🎀','🐰','🌷','🤙','✨','🫧'];for(let i=0;i<20;i++){const p=document.createElement('span');p.className='heart-pop hug-pop';p.textContent=motifs[Math.floor(Math.random()*motifs.length)];p.style.left=(x+(Math.random()*56-28))+'px';p.style.top=(y+(Math.random()*28-14))+'px';p.style.setProperty('--dx',(Math.random()*150-75)+'px');p.style.setProperty('--dy',(-75-Math.random()*75)+'px');document.body.appendChild(p);setTimeout(()=>p.remove(),1300)}toast('Лови плюшевую обнимашку от 🚤 Honda! 🧸🤙❤️');chime()}
function goTo(index){index=Math.max(0,Math.min(total-1,index));slides[index].scrollIntoView({behavior:'smooth',block:'start'});$('#menuPanel').classList.remove('open')}
function setActive(index){active=index;$('#counter').textContent=String(index+1).padStart(2,'0')+' / '+String(total).padStart(2,'0');$('#progress span').style.width=((index+1)/total*100)+'%';slides.forEach((s,i)=>s.classList.toggle('is-active',i===index));$$('#dots button').forEach((b,i)=>b.classList.toggle('active',i===index));$('#prevSlide').disabled=index===0;$('#nextSlide').textContent=index===total-1?'Сначала 🤙':'Далее 🤙'}
slides.forEach((s,i)=>{const b=document.createElement('button');b.title=(i+1)+'. '+(s.dataset.title||'Глава');b.setAttribute('aria-label','Перейти: '+(s.dataset.title||'Глава'));b.addEventListener('click',()=>goTo(i));$('#dots').appendChild(b);const m=document.createElement('button');m.innerHTML='<span>'+String(i+1).padStart(2,'0')+'</span> '+(s.dataset.title||'Глава');m.addEventListener('click',()=>goTo(i));$('#menuPanel').appendChild(m)});
$$('[data-dictionary-jump]').forEach(b=>b.addEventListener('click',()=>{const target=slides.findIndex(slide=>slide.id===b.dataset.dictionaryJump);if(target>=0)goTo(target)}));
const io=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting&&e.intersectionRatio>.55)setActive(slides.indexOf(e.target))}),{root:deck,threshold:[.55,.75]});slides.forEach(s=>io.observe(s));
$('#prevSlide').addEventListener('click',()=>goTo(active-1));$('#nextSlide').addEventListener('click',()=>goTo(active===total-1?0:active+1));$('#startStory').addEventListener('click',()=>goTo(1));$('#restartStory').addEventListener('click',()=>{goTo(0);toast('Наша история продолжается. Начнём ещё раз? 🤙')});$('#menuToggle').addEventListener('click',()=>$('#menuPanel').classList.toggle('open'));
$('#questToggle').addEventListener('click',()=>$('#questPanel').classList.toggle('open'));$('#questClose').addEventListener('click',()=>$('#questPanel').classList.remove('open'));
$$('[data-quest-jump]').forEach(b=>b.addEventListener('click',()=>{const target=slides.findIndex(s=>s.id===b.dataset.questJump);if(target>=0)goTo(target);$('#questPanel').classList.remove('open')}));
document.addEventListener('click',e=>{if(!e.target.closest('#menuPanel')&&!e.target.closest('#menuToggle'))$('#menuPanel').classList.remove('open');if(!e.target.closest('#questPanel')&&!e.target.closest('#questToggle'))$('#questPanel').classList.remove('open')});
document.addEventListener('keydown',e=>{if($('.modal.open')||$('.memory-modal.open')||$('.capsule-modal.open')||$('.smile-modal.open')||$('#adventureTicket').classList.contains('open')){if(e.key==='Escape'){closePhoto();closeVideo();closeMemoryNote();closeCapsule();closeSmile();closeAdventureTicket()}return}if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();goTo(active+1)}else if(['ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();goTo(active-1)}else if(e.key==='Home'){e.preventDefault();goTo(0)}else if(e.key==='End'){e.preventDefault();goTo(total-1)}});
let touchStart=null;deck.addEventListener('touchstart',e=>{if(e.touches.length===1)touchStart={x:e.touches[0].clientX,y:e.touches[0].clientY}},{passive:true});deck.addEventListener('touchend',e=>{if(!touchStart||!e.changedTouches.length)return;const dx=e.changedTouches[0].clientX-touchStart.x,dy=e.changedTouches[0].clientY-touchStart.y;touchStart=null;if(Math.abs(dx)>65&&Math.abs(dx)>Math.abs(dy)*1.25&&!e.target.closest('.carousel-track'))goTo(active+(dx<0?1:-1))},{passive:true});
$('#soundToggle').addEventListener('click',()=>{soundOn=!soundOn;$('#soundToggle').textContent=soundOn?'♫':'♪';toast(soundOn?'Звуковые эффекты включены ♡':'Звуковые эффекты выключены');chime()});$('#connectionBtn').addEventListener('click',e=>{popSignals(innerWidth*.5,innerHeight*.5,10);toast('Соединение 🚤 Honda × Связь 🤙 восстановлено! 🤙❤️');chime()});
$('#hugButton').addEventListener('click',()=>sendHugFrom($('#hugButton')));$('#hugAnywhere').addEventListener('click',()=>sendHugFrom($('#hugAnywhere')));
let highFiveCount=0;try{highFiveCount=Math.min(3,Number(localStorage.getItem('na-svyazi-high-five-v7')||0))}catch(e){};function paintHighFive(){const el=$('#highFiveCount');if(el)el.textContent=highFiveCount+'/3';const b=$('#highFiveBtn');if(b&&highFiveCount>=3)b.innerHTML='Пять! Приветствие доставлено 🤙❤️'}paintHighFive();$('#highFiveBtn').addEventListener('click',()=>{if(highFiveCount<3)highFiveCount++;try{localStorage.setItem('na-svyazi-high-five-v7',String(highFiveCount))}catch(e){}paintHighFive();popSignals(innerWidth*.5,innerHeight*.55,6);if(highFiveCount>=3){completeQuest('cheer');toast('Три виртуальных приветствия долетели! 🤙❤️')}else toast('Ещё одно приветствие от 🚤 Honda! 🤙❤️');chime()});
let flameCount=0;try{flameCount=Math.min(5,Number(localStorage.getItem('na-svyazi-flame-v7')||0))}catch(e){};function paintFlame(){const count=$('#flameCount'),meter=$('#flameMeter'),button=$('#feedFlame');if(count)count.textContent=flameCount+' из 5 искорок';if(meter)meter.style.width=(flameCount/5*100)+'%';if(button){button.disabled=flameCount>=5;button.textContent=flameCount>=5?'Огонёк согрет! 🔥':'Добавить искорку 🤙❤️'}if(flameCount>=5){$('#flameMessage').textContent='Получилось! Пусть ваше тепло только прибавляется. 🤙❤️';$('#flameEmoji').textContent='🔥'}}paintFlame();$('#feedFlame').addEventListener('click',()=>{if(flameCount>=5)return;flameCount++;try{localStorage.setItem('na-svyazi-flame-v7',String(flameCount))}catch(e){}paintFlame();popSignals(innerWidth*.5,innerHeight*.5,7,true);if(flameCount>=5){completeQuest('flame');toast('Огонёк согрет! Вы собрали все пять искорок 🔥🤙❤️')}else toast('Искорка добавлена! '+flameCount+'/5 🔥');chime()});
$('#nightMode').addEventListener('click',()=>{document.body.classList.toggle('night');toast(document.body.classList.contains('night')?'Ночная атмосфера включена 🌙':'Ночная атмосфера выключена');chime()});
$$('[data-scroll]').forEach(b=>b.addEventListener('click',()=>{const t=$('#'+b.dataset.scroll);t.scrollBy({left:Number(b.dataset.dir)*t.clientWidth*.78,behavior:'smooth'})}));
function updateFavoriteUI(){const counter=$('#favoriteCount');if(counter)counter.textContent='Любимые кадры: '+favoritePhotos.size+' 🤙❤️';const b=$('#photoFavorite');if(b)b.textContent=favoritePhotos.has(photoIndex)?'Убрать из любимого':'Сохранить в любимое 🤙❤️'}
function openPhoto(i){photoIndex=(i+PHOTOS.length)%PHOTOS.length;const p=PHOTOS[photoIndex];$('#largePhoto').src='/media/photos/'+encodeURIComponent(p.file);$('#photoCaption').textContent=(photoIndex+1)+' из '+PHOTOS.length+' · '+p.caption;$('#photoModal').classList.add('open');$('#photoModal').setAttribute('aria-hidden','false');viewedPhotos.add(photoIndex);if(viewedPhotos.size>=3)completeQuest('photos');updateFavoriteUI();chime()}
$('#randomPhoto').addEventListener('click',()=>{let next=Math.floor(Math.random()*PHOTOS.length);if(PHOTOS.length>1&&next===photoIndex)next=(next+1)%PHOTOS.length;openPhoto(next);toast('Случайный кадр из вашей истории 🤙❤️')});
$('#photoFavorite').addEventListener('click',()=>{if(favoritePhotos.has(photoIndex)){favoritePhotos.delete(photoIndex);toast('Кадр убран из любимого')}else{favoritePhotos.add(photoIndex);popSignals(innerWidth*.5,innerHeight*.55,7);toast('Кадр сохранён в твою копилку 🤙❤️')}updateFavoriteUI();chime()});
function closePhoto(){$('#photoModal').classList.remove('open');$('#photoModal').setAttribute('aria-hidden','true');$('#largePhoto').src=''}
$$('[data-photo-index]').forEach(b=>b.addEventListener('click',()=>openPhoto(Number(b.dataset.photoIndex))));$('#photoPrev').addEventListener('click',()=>openPhoto(photoIndex-1));$('#photoNext').addEventListener('click',()=>openPhoto(photoIndex+1));
function openVideo(i){const v=VIDEOS[i],player=$('#largeVideo');$('#videoTitle').textContent=v.title;player.src='/media/videos/'+encodeURIComponent(v.file);$('#videoModal').classList.add('open');$('#videoModal').setAttribute('aria-hidden','false');player.play().catch(()=>{})}
function closeVideo(){const p=$('#largeVideo');p.pause();p.removeAttribute('src');p.load();$('#videoModal').classList.remove('open');$('#videoModal').setAttribute('aria-hidden','true')}
$$('[data-video-index]').forEach(b=>b.addEventListener('click',()=>openVideo(Number(b.dataset.videoIndex))));


const allRealQuotes=QUOTE_GROUPS.flatMap(group=>group.quotes.map(q=>({...q,group:group.title})));let currentMemoryQuote=null;
// The two text-only categories use new Honda-written notes; chat-based categories keep source metadata.
const SMILE_POSTCARDS=[
 'Диан, пусть сегодня у тебя найдётся хотя бы одна маленькая причина улыбнуться: вкусный чай, смешное видео или спокойный вечер. А если захочешь поделиться новостью — ты знаешь, где найти 🚤 Honda. 🤙❤️',
 'Маленькое напоминание на сегодня: тебе не нужно успевать всё и сразу. Иногда лучший план — выдохнуть, улыбнуться и дать себе немного отдыха. Обнимаю, 🚤 Honda 🧸',
 'Пусть этот день будет к тебе добрым. А если вдруг станет шумно или утомительно — можно просто сделать паузу. Я на связи, Связь 🤙❤️'
];
const SMILE_FUNNY_TEXTS=['Ахахп, смешнявка)','А то я чучело любопытное','Ууууииииии, какой милашкинс 🥺🤧','Мне скучно не бывает)','Приятного аппетита барыня'];
const SMILE_SUPPORT_TEXTS=['Я всегда готов тебя выслушать и поддержать','Я всегда тебя выслушаю потому что мне интересно','Ты мне интересна как человек как друг я за тебя по-дружески переживаю и хочу чтобы у тебя все было хорошо','Ладно с тобой я готов говорить в любое время когда ты свободна'];
const SMILE_KINDS=['message','funny','photo','animation','support'];
let currentSmile=null,lastSmileKind='';
function getSavedSmiles(){try{const v=JSON.parse(localStorage.getItem('na-svyazi-smile-favorites-v1')||'[]');return Array.isArray(v)?v:[]}catch(e){return []}}
function paintSmileSaved(){const el=$('#smileSavedCount');if(el)el.textContent='Сохранено улыбок: '+getSavedSmiles().length+' ♡'}
function closeSmile(){const modal=$('#smileModal');if(!modal)return;modal.classList.remove('open');modal.setAttribute('aria-hidden','true')}
function pickSmileKind(){let choices=SMILE_KINDS.filter(k=>k!==lastSmileKind);if(!choices.length)choices=SMILE_KINDS;const k=choices[Math.floor(Math.random()*choices.length)];lastSmileKind=k;return k}
function renderSmileSurprise(){
 const kind=pickSmileKind(),content=$('#smileContent'),title=$('#smileModalTitle'),kicker=$('#smileKicker'),stamp=$('#smileStamp'),save=$('#smileSave');
 content.replaceChildren();save.classList.remove('saved');save.textContent='Сохранить в копилку ♡';
 if(kind==='message'){
  const text=SMILE_POSTCARDS[Math.floor(Math.random()*SMILE_POSTCARDS.length)];
  title.textContent='Маленькое послание';kicker.textContent='НОВАЯ ОТКРЫТКА ОТ HONDA · НЕ ИЗ ЧАТА';stamp.textContent='💌';
  const box=document.createElement('div');box.className='smile-message-copy';box.textContent='«'+text+'»';
  const author=document.createElement('span');author.className='smile-message-author';author.textContent='🚤 Honda · Глеб';box.appendChild(author);content.appendChild(box);
  currentSmile={kind,title:title.textContent,text,author:'🚤 Honda · Глеб',source:'Новое послание, специально написанное для этой кнопки'};
 }else if(kind==='funny'){
  const pool=allRealQuotes.filter(q=>SMILE_FUNNY_TEXTS.includes(q.text));
  const q=pool[Math.floor(Math.random()*pool.length)];
  title.textContent='Забавная записка';kicker.textContent='НАСТОЯЩАЯ ФРАЗА ИЗ TELEGRAM';stamp.textContent='😂';
  const box=document.createElement('div');box.className='smile-message-copy';box.textContent='«'+q.text+'»';
  const author=document.createElement('span');author.className='smile-message-author';author.textContent=(q.author==='Honda'?'🚤 Honda · Глеб':'🤙 Связь · Диана');box.appendChild(author);
  const meta=document.createElement('span');meta.className='smile-source';meta.textContent=q.date+' · '+q.group;box.appendChild(meta);content.appendChild(box);
  currentSmile={kind,title:title.textContent,text:q.text,author:q.author,source:q.date+' · '+q.group};
 }else if(kind==='photo'){
  const index=Math.floor(Math.random()*PHOTOS.length),p=PHOTOS[index];
  title.textContent='Кадр для улыбки';kicker.textContent='ОДНО ИЗ ВАШИХ ФОТОВОСПОМИНАНИЙ';stamp.textContent='📸';
  const img=document.createElement('img');img.className='smile-photo';img.src='/media/photos/'+encodeURIComponent(p.file);img.alt=p.alt||'Фотография из альбома';content.appendChild(img);
  const cap=document.createElement('span');cap.className='smile-source';cap.textContent=p.caption;content.appendChild(cap);
  currentSmile={kind,title:title.textContent,text:p.caption,photo:p.file,source:'Фотография из альбома проекта'};
 }else if(kind==='animation'){
  title.textContent='Маленькая порция милоты';kicker.textContent='АНИМАЦИЯ ДЛЯ ХОРОШЕГО НАСТРОЕНИЯ';stamp.textContent='🎀';
  const scene=document.createElement('div');scene.className='smile-animation-scene';
  ['💗','🎀','✨','🌷'].forEach(emoji=>{const el=document.createElement('span');el.className='smile-animation-float';el.textContent=emoji;scene.appendChild(el)});
  const main=document.createElement('span');main.className='smile-animation-main';main.textContent='🧸';scene.appendChild(main);content.appendChild(scene);
  const cap=document.createElement('span');cap.className='smile-source';cap.textContent='Маленький мишка прислал тебе воздушное сердечко';content.appendChild(cap);
  currentSmile={kind,title:title.textContent,text:'Маленькая анимация с мишкой, сердечками и бантиками',source:'Анимация проекта'};
  const rect=$('#smileGo').getBoundingClientRect();popSignals(rect.left+rect.width/2,rect.top+rect.height/2,12,true);
 }else{
  const pool=allRealQuotes.filter(q=>q.author==='Honda'&&SMILE_SUPPORT_TEXTS.includes(q.text));
  const q=pool[Math.floor(Math.random()*pool.length)];
  title.textContent='Honda рядом';kicker.textContent='ПОДДЕРЖКА ИЗ ВАШЕГО НАСТОЯЩЕГО ЧАТА';stamp.textContent='❤️';
  const box=document.createElement('div');box.className='smile-message-copy';box.textContent='«'+q.text+'»';
  const author=document.createElement('span');author.className='smile-message-author';author.textContent='🚤 Honda · Глеб';box.appendChild(author);
  const meta=document.createElement('span');meta.className='smile-source';meta.textContent=q.date+' · '+q.group;box.appendChild(meta);content.appendChild(box);
  currentSmile={kind,title:title.textContent,text:q.text,author:'🚤 Honda · Глеб',source:q.date+' · '+q.group};
 }
 $('#smileModal').classList.add('open');$('#smileModal').setAttribute('aria-hidden','false');
 popSignals(innerWidth*.5,innerHeight*.55,kind==='animation'?8:5);chime();
}
function openSmile(){renderSmileSurprise()}
$('#smileGo').addEventListener('click',openSmile);$('#smileAgain').addEventListener('click',renderSmileSurprise);$('#smileClose').addEventListener('click',closeSmile);
$('#smileModal').addEventListener('click',e=>{if(e.target.id==='smileModal')closeSmile()});

const FUTURE_ADVENTURES=[
 {id:'night-talk',icon:'🌙',title:'Однажды устроить самый долгий ночной разговор',note:'Пусть однажды можно будет никуда не спешить и просто разговаривать столько, сколько захочется.',label:'Главная мечта Honda × Связь'},
 {id:'funny-video',icon:'🎬',title:'Найти новое смешное видео и отправить друг другу',note:'Чтобы снова поймать тот самый момент: «АХАХА, смотри!»',label:'Ещё один общий смешной момент'},
 {id:'new-memory',icon:'📸',title:'Создать ещё одно воспоминание, которое захочется сохранить',note:'Такое маленькое событие, к которому потом будет приятно возвращаться.',label:'Новое воспоминание'}
];
let lastAdventure=-1,currentAdventure=null;
function getSavedAdventures(){try{const v=JSON.parse(localStorage.getItem('na-svyazi-future-adventures-v1')||'[]');return Array.isArray(v)?v:[]}catch(e){return []}}
function paintAdventureCount(){const el=$('#adventureSavedCount');if(el)el.textContent='Сохранено мечт: '+getSavedAdventures().length+' ♡'}
function drawFutureAdventure(){let idx=Math.floor(Math.random()*FUTURE_ADVENTURES.length);if(FUTURE_ADVENTURES.length>1&&idx===lastAdventure)idx=(idx+1+Math.floor(Math.random()*(FUTURE_ADVENTURES.length-1)))%FUTURE_ADVENTURES.length;lastAdventure=idx;currentAdventure=FUTURE_ADVENTURES[idx];const ticket=$('#adventureTicket');if(ticket.parentElement!==document.body)document.body.appendChild(ticket);$('#adventureTicketIcon').textContent=currentAdventure.icon;$('#adventureTicketLabel').textContent=currentAdventure.label;$('#adventureTicketTitle').textContent=currentAdventure.title;$('#adventureTicketNote').textContent=currentAdventure.note;ticket.classList.add('open');ticket.setAttribute('aria-hidden','false');$('#adventureSave').disabled=false;$('#adventureSave').classList.remove('saved');$('#adventureSave').textContent='Сохранить мечту ♡';const rect=$('#adventureDraw').getBoundingClientRect();popSignals(rect.left+rect.width/2,rect.top+rect.height/2,9,true);chime()}
$('#adventureDraw').addEventListener('click',drawFutureAdventure);
function closeAdventureTicket(){const el=$('#adventureTicket');if(el){el.classList.remove('open');el.setAttribute('aria-hidden','true')}}
$('#adventureTicketClose').addEventListener('click',closeAdventureTicket);$('#adventureAgain').addEventListener('click',drawFutureAdventure);
$('#adventureSave').addEventListener('click',()=>{if(!currentAdventure)return;const saved=getSavedAdventures();if(!saved.some(v=>v.id===currentAdventure.id))saved.push({...currentAdventure,savedAt:new Date().toISOString()});try{localStorage.setItem('na-svyazi-future-adventures-v1',JSON.stringify(saved))}catch(e){toast('Браузер не разрешил сохранить мечту');return}$('#adventureSave').disabled=true;$('#adventureSave').classList.add('saved');$('#adventureSave').textContent='Мечта сохранена ✓';paintAdventureCount();toast('Пусть эта мечта однажды станет воспоминанием ♡');chime()});
paintAdventureCount();

$('#smileSave').addEventListener('click',()=>{if(!currentSmile)return;const saved=getSavedSmiles();const item={...currentSmile,savedAt:new Date().toISOString()};const key=JSON.stringify([item.kind,item.text,item.photo||'',item.source||'']);if(!saved.some(v=>JSON.stringify([v.kind,v.text,v.photo||'',v.source||''])===key))saved.push(item);try{localStorage.setItem('na-svyazi-smile-favorites-v1',JSON.stringify(saved))}catch(e){toast('Браузер не разрешил сохранить улыбку');return}$('#smileSave').classList.add('saved');$('#smileSave').textContent='Сохранено ✓';paintSmileSaved();toast('Эта улыбка останется в твоей копилке ♡');chime()});
paintSmileSaved();

function openMemoryNote(){if(!allRealQuotes.length)return;currentMemoryQuote=allRealQuotes[Math.floor(Math.random()*allRealQuotes.length)];$('#memoryAuthor').textContent=currentMemoryQuote.author==='Honda'?'🚤 Honda · Глеб':'🤙 Связь · Диана';$('#memoryText').textContent='«'+currentMemoryQuote.text+'»';$('#memoryMeta').textContent=currentMemoryQuote.date+' · '+currentMemoryQuote.group;$('#memoryModal').classList.add('open');$('#memoryModal').setAttribute('aria-hidden','false');$('#memorySave').textContent='Сохранить в копилку 🤙❤️';completeQuest('note');popSignals(innerWidth*.5,innerHeight*.58,8);chime()}
function closeMemoryNote(){$('#memoryModal').classList.remove('open');$('#memoryModal').setAttribute('aria-hidden','true')}
$$('.open-random-note').forEach(button=>button.addEventListener('click',openMemoryNote));$('#memoryFromEnd').addEventListener('click',openMemoryNote);$('#memoryAgain').addEventListener('click',openMemoryNote);$('#memoryClose').addEventListener('click',closeMemoryNote);$('#memoryModal').addEventListener('click',e=>{if(e.target.id==='memoryModal')closeMemoryNote()});
$('#memorySave').addEventListener('click',()=>{if(!currentMemoryQuote)return;let saved=[];try{saved=JSON.parse(localStorage.getItem('na-svyazi-favorite-notes-v6')||'[]')}catch(e){}const key=currentMemoryQuote.rawdate+'|'+currentMemoryQuote.author+'|'+currentMemoryQuote.text;if(!saved.includes(key))saved.push(key);try{localStorage.setItem('na-svyazi-favorite-notes-v6',JSON.stringify(saved))}catch(e){}$('#memorySave').textContent='Сохранено в копилку ✓';completeQuest('quote');toast('Записка сохранена. Можно перечитать её снова 🤙❤️');popSignals(innerWidth*.5,innerHeight*.58,8);chime()});
$('#flowerGift').addEventListener('click',()=>{popSignals(innerWidth*.5,innerHeight*.55,26,true);completeQuest('bouquet');toast('Для тебя, Диана, маленький букет от 🚤 Honda 🌷🤙❤️');chime()});

$$('.quote-save').forEach(b=>b.addEventListener('click',()=>{b.classList.add('saved');b.textContent='Сохранено в копилку ✓';completeQuest('quote');chime();popSignals(b.getBoundingClientRect().left+28,b.getBoundingClientRect().top+8,5)}));$$('[data-close="photo"]').forEach(b=>b.addEventListener('click',closePhoto));$$('[data-close="video"]').forEach(b=>b.addEventListener('click',closeVideo));$('#photoModal').addEventListener('click',e=>{if(e.target.id==='photoModal')closePhoto()});$('#videoModal').addEventListener('click',e=>{if(e.target.id==='videoModal')closeVideo()});
$$('[data-count]').forEach(el=>{const target=Number(el.dataset.count);let done=false;const obs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&!done){done=true;const start=performance.now(),duration=850;function tick(now){const p=Math.min(1,(now-start)/duration);el.textContent=Math.floor(target*(1-Math.pow(1-p,3))).toLocaleString('ru-RU');if(p<1)requestAnimationFrame(tick)}requestAnimationFrame(tick);obs.disconnect()}}),{threshold:.3});obs.observe(el)});
$$('[data-achievement]').forEach(b=>b.addEventListener('click',()=>{b.classList.toggle('open');chime()}));
const quiz=[
 {q:'Когда началась история 🚤 Honda и Связи 🤙?',a:['1 сентября 2026 года','9 сентября 2026 года','1 декабря 2026 года'],correct:0,ok:'Именно так! С этого дня начинается ваша история. ♡',bad:'Подсказка: это было в первый день сентября.'},
 {q:'Где вы любите устраивать ночные созвоны?',a:['В обычных звонках','В Google Meet','В TikTok'],correct:1,ok:'Верно! Ночные разговоры в Google Meet 🌙',bad:'Подумай о платформе, которую вы упоминали.'},
 {q:'Сколько дней огонька было на скриншоте?',a:['14 дней','30 дней','44 дня'],correct:2,ok:'Да! На скриншоте было 44 дня огонька 🔥',bad:'Подсказка спрятана в разделе про TikTok.'},
 {q:'Какое слово стало вашей маленькой традицией?',a:['До встречи','Связь)','Спокойной ночи'],correct:1,ok:'Связь! 🤙 Кажется, это слово уже стало частью вашей истории.',bad:'Это слово встречается в переписке снова и снова.'}
];let qi=0,score=0,answered=false;
function renderQuestion(){const q=quiz[qi];$('#gameStep').textContent='ВОПРОС '+(qi+1)+' ИЗ '+quiz.length;$('#gameQuestion').textContent=q.q;$('#gameAnswers').innerHTML='';$('#gameFeedback').textContent='';$('#gameNext').hidden=true;answered=false;$('#gameDots').innerHTML=quiz.map((_,i)=>'<i class="'+(i<=qi?'active':'')+'"></i>').join('');q.a.forEach((t,i)=>{const b=document.createElement('button');b.className='answer';b.textContent=t;b.addEventListener('click',()=>{if(answered)return;answered=true;$$('.answer',$('#gameAnswers')).forEach((x,j)=>{x.disabled=true;if(j===q.correct)x.classList.add('correct')});if(i===q.correct){score++;$('#gameFeedback').textContent=q.ok;popSignals(b.getBoundingClientRect().left+40,b.getBoundingClientRect().top,5)}else{b.classList.add('wrong');$('#gameFeedback').textContent=q.bad}$('#gameNext').hidden=false;$('#gameNext').textContent=qi===quiz.length-1?'Узнать результат 🤙':'Следующий вопрос →';chime()});$('#gameAnswers').appendChild(b)})}
$('#gameNext').addEventListener('click',()=>{if(!answered)return;if(qi<quiz.length-1){qi++;renderQuestion()}else{completeQuest('quiz');$('#friendGame').innerHTML='<div style="text-align:center;padding:10px"><div style="font-size:47px">'+(score===4?'🏆':score>=2?'💗':'🌷')+'</div><h3 style="font-family:Georgia,serif;color:#986681">Твоя память о нашей истории!</h3><p>Правильных ответов: '+score+' из '+quiz.length+'</p><p style="color:var(--muted);font-size:13px">Главное — не количество правильных ответов, а то, что впереди ещё столько общих воспоминаний.</p><button class="btn small" id="againQuiz">Пройти ещё раз</button></div>';$('#againQuiz').addEventListener('click',()=>{qi=0;score=0;renderQuestion()});popSignals(innerWidth/2,innerHeight/2,12)}});renderQuestion();
if($('#secretResult'))$('#secretResult').textContent='Найдено: '+collected.size+' из 5 🤙❤️';
$$('[data-collect]').forEach(b=>{if(collected.has(b.dataset.collect)){b.classList.add('found');b.textContent='✓'}b.addEventListener('click',()=>{if(collected.has(b.dataset.collect))return;collected.add(b.dataset.collect);try{localStorage.setItem('na-svyazi-signals-v6',JSON.stringify([...collected]))}catch(e){}b.classList.add('found');b.textContent='✓';$('#secretResult').textContent='Найдено: '+collected.size+' из 5 🤙❤️';popSignals(b.getBoundingClientRect().left+25,b.getBoundingClientRect().top+20,7);if(collected.size===5){$('#secretResult').textContent='Все пять знаков найдены! Наша дружба продолжается и никогда не закончится. 🤙❤️';toast('Секрет открыт! Ты собрала всю коллекцию 🤙❤️');completeQuest('signals')}chime()})});
function toggleLetter(){const open=$('#letterContent').classList.toggle('open');$('#envelope').classList.toggle('open',open);$('#openLetter').textContent=open?'Закрыть письмо':'Открыть письмо 🤙';if(open){completeQuest('letter');popSignals(innerWidth/2,innerHeight*.64,10);chime()}}$('#openLetter').addEventListener('click',toggleLetter);$('#envelope').addEventListener('click',toggleLetter);
let logoClicks=0,logoTimer;$('#brandLogo').addEventListener('click',()=>{logoClicks++;clearTimeout(logoTimer);logoTimer=setTimeout(()=>logoClicks=0,1800);if(logoClicks>=5){logoClicks=0;toast('Секрет 🚤 Honda × Связь 🤙: всегда оставаться на связи! 🤙');popSignals(innerWidth/2,80,10)}});
const capsuleWishes=[
 'Пусть у вас будет ещё тысяча поводов написать друг другу простое «ты как?» — и получить в ответ что-то тёплое.',
 'Пусть ночных разговоров будет столько, сколько захочется, а после каждого останется ощущение, что день стал лучше.',
 'Пусть впереди ждут новые встречи, смешные случайности, общие шутки и фотографии, которые захочется пересматривать.',
 'Пусть ваша маленькая традиция «всё, давай связь» всегда напоминает: вы можете написать друг другу и просто быть рядом.',
 'Пусть огонёк будет не только в приложении, но и в вашем желании беречь эту дружбу долгие-долгие годы.'
];let capsuleIndex=-1;function showCapsuleWish(){capsuleIndex=(capsuleIndex+1+Math.floor(Math.random()*capsuleWishes.length))%capsuleWishes.length;$('#capsuleTitle').textContent=['Для новых разговоров','Для тёплых встреч','Для будущих воспоминаний','Для вашей традиции','Для вашей связи'][capsuleIndex];$('#capsuleText').textContent=capsuleWishes[capsuleIndex];popSignals(innerWidth*.5,innerHeight*.56,11,true);chime()}
function openCapsule(){showCapsuleWish();$('#capsuleModal').classList.add('open');$('#capsuleModal').setAttribute('aria-hidden','false');completeQuest('capsule')}
function closeCapsule(){ $('#capsuleModal').classList.remove('open');$('#capsuleModal').setAttribute('aria-hidden','true') }
$('#openCapsule').addEventListener('click',openCapsule);$('#openRewardCapsule').addEventListener('click',openCapsule);$('#capsuleAgain').addEventListener('click',showCapsuleWish);$('#capsuleClose').addEventListener('click',closeCapsule);$('#capsuleClose2').addEventListener('click',closeCapsule);$('#capsuleModal').addEventListener('click',e=>{if(e.target.id==='capsuleModal')closeCapsule()});
const feedbackCopy={
 moved:'Спасибо тебе за эту реакцию. Мне очень хотелось, чтобы ты увидела, как много тёплых моментов уже есть в нашей истории. И впереди у нас ещё столько всего! 🤙❤️',
 smile:'Вот такой реакции я и надеялся добиться! Пусть поводов улыбаться будет ещё больше — наша история ведь продолжается. 🤙❤️',
 liked:'Мне очень приятно это слышать. Сохрани эту историю, чтобы иногда возвращаться к нашим маленьким воспоминаниям. И обязательно будем создавать новые! 🤙❤️',
 again:'Тогда возвращайся к самому началу и листай ещё раз. Здесь каждая глава — только маленькая часть того, что ждёт нас впереди. 🤙❤️'
};
$$('[data-reaction]').forEach(button=>button.addEventListener('click',()=>{
  $$('[data-reaction]').forEach(item=>item.classList.remove('selected'));
  button.classList.add('selected');
  const response=$('#feedbackResponse');
  response.textContent=feedbackCopy[button.dataset.reaction]||'Спасибо, что поделилась впечатлением! Наша история продолжается. 🤙❤️';
  response.hidden=false;
  popSignals(innerWidth*.5,innerHeight*.58,12);
  chime();
}));
$('#feedbackReplay').addEventListener('click',()=>{goTo(0);toast('Возвращаемся к началу нашей истории 🤙❤️')});

// Interactive constellation: each star opens its source-grounded Telegram moment.
const callMoments = [{"date": "04 НОЯБРЯ 2026", "time": "19:42", "tag": "Первая отметка", "quote": "Прямая линия с Игорьком)", "quote_time": "19:43", "author": "Honda", "note": "Сразу после ссылки Глеб написал: «Тыкай», а затем — эту шутливую подпись."}, {"date": "05 НОЯБРЯ 2026", "time": "20:11", "tag": "Связь поймана", "quote": "Соединение крутится-крутится-крутится", "quote_time": "20:11", "author": "Связь", "note": "Через несколько секунд в переписке появляется: «О, добра»."}, {"date": "08 НОЯБРЯ 2026", "time": "21:51", "tag": "Вечерний сигнал", "quote": "Вечером звони всё расскажу", "quote_time": "16:00", "author": "Honda", "note": "Днём договорились созвониться вечером; вечером появилась ссылка Google Meet."}, {"date": "09 НОЯБРЯ 2026", "time": "20:43", "tag": "Ссылка отправлена", "quote": "Я тебе ссылку скину", "quote_time": "20:14", "author": "Honda", "note": "Диана ответила: «Добра», а позже в чате появилась ссылка."}, {"date": "11 НОЯБРЯ 2026", "time": "19:03", "tag": "Фирменный зов", "quote": "Свяяяяязь", "quote_time": "19:09", "author": "Honda", "note": "После ссылки Глеб сначала написал «связь», а затем растянул любимое обращение."}, {"date": "12 НОЯБРЯ 2026", "time": "20:32", "tag": "Старлинк на связи", "quote": "Вижу-вижу, тут старлинка прорвало, около 21 подключусь", "quote_time": "20:40", "author": "Связь", "note": "Перед этим прозвучало обращение: «Диааааныч связь»."}, {"date": "17 НОЯБРЯ 2026", "time": "20:20", "tag": "Куку, Диан", "quote": "Диаааан · Куку", "quote_time": "20:21", "author": "Honda", "note": "Два коротких сообщения сразу после отправки ссылки."}, {"date": "19 НОЯБРЯ 2026", "time": "21:08", "tag": "Когда неудобно печатать", "quote": "Можем поговорить, если хочешь. Просто у меня руки заняты и не удобно печатать", "quote_time": "21:05", "author": "Связь", "note": "Глеб ответил «Давай, сейчас сделаю», отправил ссылку, а Диана написала, что подключится через пять минут."}, {"date": "21 НОЯБРЯ 2026", "time": "22:53", "tag": "Поздний вечер", "quote": "Вот только завалилась в комнату", "quote_time": "22:51", "author": "Связь", "note": "Перед ссылкой Глеб спросил: «А ты сейчас где?»"}, {"date": "24 НОЯБРЯ 2026", "time": "21:58", "tag": "Можно просто рассказывать", "quote": "Давай, только я буду зубы чистить, так что ты пока что-нибудь расскажешь", "quote_time": "21:57", "author": "Связь", "note": "Глеб ответил «Оки», а затем отправил ссылку Google Meet."}, {"date": "26 НОЯБРЯ 2026", "time": "22:19", "tag": "Ещё три минутки", "quote": "Да уже можешь кидать, минуты три и я подключусь", "quote_time": "22:17", "author": "Связь", "note": "После «Оки)» Глеб отправил ссылку. В переписке сохранилась эта договорённость."}, {"date": "27 НОЯБРЯ 2026", "time": "20:48", "tag": "Договорю и подключусь", "quote": "Договорю с Никитосом и подключусь", "quote_time": "20:51", "author": "Связь", "note": "Перед ссылкой Глеб позвал: «Дианка свяяяяязь»."}, {"date": "30 НОЯБРЯ 2026", "time": "20:46", "tag": "Финальная отметка ноября", "quote": "Свяяяяязь) 😜", "quote_time": "20:46", "author": "Honda", "note": "В этот день вы оба обменялись коротким «Связь)» ещё днём."}];
let activeCall=0;
function showCallMoment(index){activeCall=(index+callMoments.length)%callMoments.length;const d=callMoments[activeCall];
 $('#callTag').textContent=d.tag;$('#callDate').textContent=d.date;$('#callTime').textContent='Отметка в чате · '+d.time;$('#callQuote').textContent='«'+d.quote+'»';$('#callNote').textContent=d.note;$('#callAuthor').textContent=(d.author==='Honda'?'🚤 Honda':'🤙 Связь')+' · '+d.quote_time;$('#callNumber').textContent=String(activeCall+1).padStart(2,'0')+' / '+String(callMoments.length).padStart(2,'0');
 $$('.call-star').forEach((b,i)=>{b.classList.toggle('active',i===activeCall);b.setAttribute('aria-pressed',String(i===activeCall))});}
$$('.call-star').forEach(b=>b.addEventListener('click',()=>showCallMoment(Number(b.dataset.callIndex))));
$('#callPrev').addEventListener('click',()=>showCallMoment(activeCall-1));$('#callNext').addEventListener('click',()=>showCallMoment(activeCall+1));

setActive(0);
</script>
</body></html>
'''

def _safe(value):
    return html.escape(str(value), quote=True)

def _render_dictionary_entry(entry, index):
    voices = entry['voices']
    voices = voices.replace('Диана 🤙', '🤙 Связь').replace('Глеб', '🚤 Honda').replace('Диана', '🤙 Связь')
    voice_bits = [part.strip() for part in voices.split('·') if part.strip()]
    voices_html = ''.join(f'<span>{_safe(part)}</span>' for part in voice_bits)
    examples_html = []
    for j, example in enumerate(entry['examples']):
        is_honda = example['author'].startswith('Honda')
        author = 'Honda' if is_honda else 'Связь'
        mark = '🚤' if is_honda else '🤙'
        side = 'from-honda' if is_honda else 'from-svyaz'
        source_id = entry['source_ids'][j]
        examples_html.append(
            f'<div class="dictionary-example {side}" data-source-id="{_safe(source_id)}">'
            f'<div class="dictionary-example-head"><span class="dictionary-example-author"><span class="mark">{mark}</span>{author}</span>'
            f'<time>{_safe(example["date"])}</time></div><p>{_safe(example["text"])}</p></div>'
        )
    return (
        f'<article class="dictionary-entry"><div class="dictionary-entry-top">'
        f'<span class="dictionary-entry-index">СЛОВО № {index:02d}</span>'
        f'<span class="dictionary-entry-count">{_safe(entry["count"])}</span></div>'
        f'<h3>{_safe(entry["word"])}</h3><p class="dictionary-entry-meaning">{_safe(entry["meaning"])}</p>'
        f'<div class="dictionary-entry-voices">{voices_html}</div>'
        f'<div class="dictionary-examples">{"".join(examples_html)}</div></article>'
    )


def _render_dictionary_slides():
    data = DICTIONARY_DATA['slides']
    intro = (
        '<section class="slide dictionary-slide dictionary-cover" id="slide-dictionary-intro" data-title="Словарь вашей дружбы">'
        '<div class="slide-inner dictionary-inner"><div class="section-head">'
        '<div class="section-kicker">Новая глава · ваш собственный язык</div>'
        '<h2>Словарь вашей дружбы 📖</h2>'
        '<p>Есть слова, которые для всех обычные, а для вас двоих уже стали маленькими сигналами. Мы собрали их из настоящей переписки — с вашими интонациями, авторами и датами.</p></div>'
        '<div class="dictionary-cover-board"><span class="dictionary-cover-ribbon"><b>🚤</b> HONDA <span>×</span> СВЯЗЬ <b>🤙</b></span>'
        '<h3 class="dictionary-cover-title">Слова, по которым узнаёшь своих</h3>'
        '<p class="dictionary-cover-copy">Никаких придуманных цитат: только ваши реальные выражения и маленькие ритуалы из Telegram. Нажми на раздел, чтобы открыть его.</p>'
        '<div class="dictionary-cover-stats"><div class="dictionary-cover-stat"><strong>11</strong><span>слов и выражений</span></div>'
        '<div class="dictionary-cover-stat"><strong>21</strong><span>проверенных примеров</span></div>'
        '<div class="dictionary-cover-stat"><strong>3</strong><span>части вашего словаря</span></div></div></div>'
        '<div class="dictionary-index">'
        '<button class="dictionary-index-card" data-dictionary-jump="slide-dictionary-signals"><span class="dictionary-index-no">01</span><span><b>Короткие сигналы</b><small>«Оки», «Куку», «Свяяяяязь»</small></span></button>'
        '<button class="dictionary-index-card" data-dictionary-jump="slide-dictionary-reactions"><span class="dictionary-index-no">02</span><span><b>Фирменные реакции</b><small>Ваши узнаваемые ответы</small></span></button>'
        '<button class="dictionary-index-card" data-dictionary-jump="slide-dictionary-rituals"><span class="dictionary-index-no">03</span><span><b>Маленькие ритуалы</b><small>Утро, кружочки и спокойной ночи</small></span></button>'
        '</div><div class="dictionary-source-note">Все примеры сверены с оригинальным экспортом Telegram · 🚤 Honda × Связь 🤙</div></div></section>'
    )
    pages = [intro]
    category_specs = [
        ('slide-dictionary-signals', data[1], 'dictionary-grid-three', '💬', 'Короткие сигналы', 'Иногда одного слова вполне достаточно', 'Эти короткие слова помогают быстро понять друг друга — без длинных объяснений.'),
        ('slide-dictionary-reactions', data[2], 'dictionary-grid-two', '🎀', 'Фирменные реакции', 'По одному слову — и уже понятно настроение', 'Некоторые реакции настолько узнаваемые, что со временем сами становятся частью вашего общего языка.'),
        ('slide-dictionary-rituals', data[3], 'dictionary-grid-two', '🌙', 'Маленькие ритуалы', 'То, что повторяется и становится своим', 'Утренние приветствия, кружочки и пожелания на ночь — маленькие моменты, которые повторяются и создают чувство близости.'),
    ]
    item_no = 1
    for slide_id, section, grid_class, icon, title, subtitle, intro_text in category_specs:
        entries = []
        for entry in section['entries']:
            entries.append(_render_dictionary_entry(entry, item_no))
            item_no += 1
        pages.append(
            f'<section class="slide dictionary-slide" id="{slide_id}" data-title="{_safe(title)}">'
            f'<div class="slide-inner dictionary-inner"><div class="section-head">'
            f'<div class="section-kicker">Словарь вашей дружбы · {section["page"]} / 04</div>'
            f'<h2>{_safe(title)} {icon}</h2><p>{_safe(subtitle)}. {_safe(intro_text)}</p></div>'
            f'<div class="dictionary-grid {grid_class}">{"".join(entries)}</div>'
            f'<div class="dictionary-swipe-note">Листай карточки в сторону, чтобы увидеть остальные →</div>'
            f'<div class="dictionary-source-note">Примеры приведены дословно из Telegram; частота указана по всему экспортированному чату · 🚤 Honda × Связь 🤙</div>'
            f'</div></section>'
        )
    return pages


CALLS_DATA = [{'date': '04 НОЯБРЯ 2026', 'time': '19:42', 'tag': 'Первая отметка', 'quote': 'Прямая линия с Игорьком)', 'quote_time': '19:43', 'author': 'Honda', 'note': 'Сразу после ссылки Глеб написал: «Тыкай», а затем — эту шутливую подпись.'}, {'date': '05 НОЯБРЯ 2026', 'time': '20:11', 'tag': 'Связь поймана', 'quote': 'Соединение крутится-крутится-крутится', 'quote_time': '20:11', 'author': 'Связь', 'note': 'Через несколько секунд в переписке появляется: «О, добра».'}, {'date': '08 НОЯБРЯ 2026', 'time': '21:51', 'tag': 'Вечерний сигнал', 'quote': 'Вечером звони всё расскажу', 'quote_time': '16:00', 'author': 'Honda', 'note': 'Днём договорились созвониться вечером; вечером появилась ссылка Google Meet.'}, {'date': '09 НОЯБРЯ 2026', 'time': '20:43', 'tag': 'Ссылка отправлена', 'quote': 'Я тебе ссылку скину', 'quote_time': '20:14', 'author': 'Honda', 'note': 'Диана ответила: «Добра», а позже в чате появилась ссылка.'}, {'date': '11 НОЯБРЯ 2026', 'time': '19:03', 'tag': 'Фирменный зов', 'quote': 'Свяяяяязь', 'quote_time': '19:09', 'author': 'Honda', 'note': 'После ссылки Глеб сначала написал «связь», а затем растянул любимое обращение.'}, {'date': '12 НОЯБРЯ 2026', 'time': '20:32', 'tag': 'Старлинк на связи', 'quote': 'Вижу-вижу, тут старлинка прорвало, около 21 подключусь', 'quote_time': '20:40', 'author': 'Связь', 'note': 'Перед этим прозвучало обращение: «Диааааныч связь».'}, {'date': '17 НОЯБРЯ 2026', 'time': '20:20', 'tag': 'Куку, Диан', 'quote': 'Диаааан · Куку', 'quote_time': '20:21', 'author': 'Honda', 'note': 'Два коротких сообщения сразу после отправки ссылки.'}, {'date': '19 НОЯБРЯ 2026', 'time': '21:08', 'tag': 'Когда неудобно печатать', 'quote': 'Можем поговорить, если хочешь. Просто у меня руки заняты и не удобно печатать', 'quote_time': '21:05', 'author': 'Связь', 'note': 'Глеб ответил «Давай, сейчас сделаю», отправил ссылку, а Диана написала, что подключится через пять минут.'}, {'date': '21 НОЯБРЯ 2026', 'time': '22:53', 'tag': 'Поздний вечер', 'quote': 'Вот только завалилась в комнату', 'quote_time': '22:51', 'author': 'Связь', 'note': 'Перед ссылкой Глеб спросил: «А ты сейчас где?»'}, {'date': '24 НОЯБРЯ 2026', 'time': '21:58', 'tag': 'Можно просто рассказывать', 'quote': 'Давай, только я буду зубы чистить, так что ты пока что-нибудь расскажешь', 'quote_time': '21:57', 'author': 'Связь', 'note': 'Глеб ответил «Оки», а затем отправил ссылку Google Meet.'}, {'date': '26 НОЯБРЯ 2026', 'time': '22:19', 'tag': 'Ещё три минутки', 'quote': 'Да уже можешь кидать, минуты три и я подключусь', 'quote_time': '22:17', 'author': 'Связь', 'note': 'После «Оки)» Глеб отправил ссылку. В переписке сохранилась эта договорённость.'}, {'date': '27 НОЯБРЯ 2026', 'time': '20:48', 'tag': 'Договорю и подключусь', 'quote': 'Договорю с Никитосом и подключусь', 'quote_time': '20:51', 'author': 'Связь', 'note': 'Перед ссылкой Глеб позвал: «Дианка свяяяяязь».'}, {'date': '30 НОЯБРЯ 2026', 'time': '20:46', 'tag': 'Финальная отметка ноября', 'quote': 'Свяяяяязь) 😜', 'quote_time': '20:46', 'author': 'Honda', 'note': 'В этот день вы оба обменялись коротким «Связь)» ещё днём.'}]

def _render_calls_slide():
    positions = [(13,22),(32,13),(51,25),(72,16),(87,34),(68,47),(42,43),(18,58),(34,78),(57,67),(80,78),(91,58),(52,90)]
    stars=[]
    for i, (x,y) in enumerate(positions):
        stars.append(f'<button class="call-star{" active" if i==0 else ""}" style="left:{x}%;top:{y}%" data-call-index="{i}" aria-label="Созвон {i+1}: {_safe(CALLS_DATA[i]["date"])}" aria-pressed="{str(i==0).lower()}">{i+1:02d}</button>')
    paths='M 13 22 L 32 13 L 51 25 L 72 16 L 87 34 L 68 47 L 42 43 L 18 58 L 34 78 L 57 67 L 80 78 L 91 58'
    first=CALLS_DATA[0]
    return (
      '<section class="slide calls-slide" id="slide-calls-map" data-title="Карта созвонов"><div class="slide-inner">'
      '<div class="section-head"><div class="section-kicker">Ночная глава · ваши сигналы друг другу</div><h2>Карта созвонов 🌙</h2><p>Тринадцать отметок Google Meet в вашей переписке. Нажми на звёздочку — и откроется маленький фрагмент того вечера.</p></div>'
      '<div class="calls-board"><div class="calls-sky"><svg class="calls-constellation" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="'+paths+'"/></svg>'+''.join(stars)+'<div class="calls-sky-caption">🚤 Honda × Связь 🤙 · ноябрь 2026</div></div>'
      '<article class="calls-detail" id="callDetail" aria-live="polite"><div class="calls-detail-kicker" id="callTag">'+_safe(first['tag'])+'</div><h3 id="callDate">'+_safe(first['date'])+'</h3><div class="calls-detail-time" id="callTime">Отметка в чате · '+_safe(first['time'])+'</div><blockquote id="callQuote">«'+_safe(first['quote'])+'»</blockquote><p class="calls-detail-note" id="callNote">'+_safe(first['note'])+'</p><div class="calls-detail-author" id="callAuthor">'+('🚤 Honda' if first['author']=='Honda' else '🤙 Связь')+' · '+_safe(first['quote_time'])+'</div><div class="calls-detail-nav"><button type="button" id="callPrev">← Предыдущая</button><span id="callNumber">01 / 13</span><button type="button" id="callNext">Следующая →</button></div></article></div>'
      '<div class="calls-footnote"><span><b>Важно:</b> отмечены отправленные в чате ссылки Google Meet, а не подтверждённая длительность звонков.</span><span>Все цитаты — из Telegram · 🚤🤙❤️</span></div>'
      '</div></section>'
    )

def render_page():
    page = PAGE
    timeline_html=[]
    for item in TIMELINE:
        timeline_html.append('<article class="time-card"><div class="time-date">'+_safe(item['date'])+'</div><h3>'+_safe(item['symbol'])+' '+_safe(item['title'])+'</h3><p>'+_safe(item['text'])+'</p><span class="time-tag">'+_safe(item['tag'])+'</span></article>')
    photo_cards=[]
    tilts=[-2,1.4,-1,2,-1.5,1]
    for i,photo in enumerate(PHOTOS):
        photo_cards.append(f'<button class="photo-card" style="--tilt:{tilts[i%len(tilts)]}deg" data-photo-index="{i}" aria-label="Открыть фотографию {i+1}"><img src="/media/photos/{_safe(photo["file"])}" loading="lazy" alt="{_safe(photo["alt"])}"><span>{_safe(photo["caption"])}</span></button>')
    video_cards=[]
    for i,video in enumerate(VIDEOS):
        video_cards.append(f'<button class="video-card" data-video-index="{i}"><div class="video-thumb"><img src="/media/posters/{_safe(video["poster"])}" loading="lazy" alt="Обложка видео"><span class="play">▶</span></div><div class="video-info"><strong>{_safe(video["title"])}</strong><span>{_safe(video["description"])}</span></div></button>')
    achievements_html=[]
    for item in ACHIEVEMENTS:
        achievements_html.append('<button class="achievement-card" data-achievement><span class="achievement-icon">'+_safe(item['icon'])+'</span><strong>'+_safe(item['title'])+'</strong><small>'+_safe(item['short'])+'</small><span class="achievement-detail">'+_safe(item['detail'])+'</span></button>')
    quote_slides=[]
    for i,group in enumerate(QUOTE_GROUPS):
        cards=[]
        for quote in group['quotes']:
            is_honda = quote['author']=='Honda'
            side='from-honda' if is_honda else 'from-svyaz'
            author_mark = '🚤' if is_honda else '🤙'
            cards.append(f'<article class="chat-card {side}"><div class="chat-head"><span class="quote-author"><span class="quote-avatar">{author_mark}</span><b>{_safe(quote["author"])}</b></span><span class="quote-date">{_safe(quote["date"])}</span></div><div class="chat-text">{_safe(quote["text"])}</div><div class="chat-card-foot"><span>ИЗ ЧАТА TELEGRAM</span><span class="chat-spark">🚤🤙❤️</span></div><button class="quote-save" type="button">Сохранить фразу 🤙❤️</button></article>')
        theme = (i % 10) + 1
        quote_slides.append(f'<section class="slide quote-slide quote-theme-{theme}" id="slide-quote-{i+1}" data-title="{_safe(group["title"])}"><div class="slide-inner quote-inner"><div class="quote-topline"><span class="quote-chapter-tag">🚤🤙❤️ КУСОЧКИ ВАШЕЙ ИСТОРИИ</span><span class="quote-count">{len(group["quotes"])} настоящих сообщений</span></div><div class="section-head"><div class="section-kicker">Глава {i+1} · ваши слова</div><h2>{_safe(group["title"])}</h2><p>{_safe(group["intro"])}</p></div><div class="chat-grid">{"".join(cards)}</div><div class="quote-swipe-hint" aria-hidden="true">Листай настоящие сообщения в сторону →</div><div class="quote-bottomline"><button class="btn small soft open-random-note">Получить случайную записку ✉️</button><span>Из вашего чата Telegram</span><span class="quote-bottom-mark">🚤🤙❤️</span><span>Такие слова хочется сохранить</span></div></div></section>')
    dictionary_slides = _render_dictionary_slides()
    interleaved_quote_slides = []
    for quote_index, quote_slide in enumerate(quote_slides):
        interleaved_quote_slides.append(quote_slide)
        dictionary_after = {0:0, 2:1, 5:2, 8:3}.get(quote_index)
        if dictionary_after is not None:
            interleaved_quote_slides.append(dictionary_slides[dictionary_after])
    adventures_slide = '<section class="slide adventure-slide" id="slide-adventures" data-title="Будущие приключения"><div class="slide-inner"><div class="section-head"><div class="section-kicker">Глава о том, что ещё впереди · 🚤 × 🤙</div><h2>Генератор будущих приключений ✨</h2><p>Не все воспоминания уже случились. Некоторые только ждут своего времени.</p></div><div class="adventure-wrap"><article class="adventure-dream"><div class="adventure-ribbon">🌟 ГЛАВНАЯ МЕЧТА HONDA × СВЯЗЬ</div><div class="adventure-moon" aria-hidden="true">🌙</div><h3>Однажды устроить самый долгий ночной разговор</h3><p>Без спешки заканчивать разговор. Просто ещё немного поболтать, посмеяться и встретить вместе новый день.</p><div class="adventure-signature">🚤 Honda × Связь 🤙 · однажды обязательно</div></article><div class="adventure-side"><article class="adventure-card"><span class="adventure-card-icon">🎬</span><h4>Найти новое смешное видео и отправить друг другу</h4><p>Чтобы снова вместе рассмеяться над какой-нибудь находкой.</p></article><article class="adventure-card"><span class="adventure-card-icon">📸</span><h4>Создать ещё одно воспоминание, которое захочется сохранить</h4><p>И однажды добавить его в вашу общую историю.</p></article></div></div><div class="adventure-actions"><button class="adventure-draw" id="adventureDraw" type="button">🎟️ Вытянуть билет на приключение</button><span class="adventure-saved" id="adventureSavedCount">Сохранено мечт: 0 ♡</span></div><article class="adventure-ticket" id="adventureTicket" role="dialog" aria-modal="true" aria-live="polite" aria-hidden="true"><button class="adventure-ticket-close" id="adventureTicketClose" type="button" aria-label="Закрыть билет">×</button><div class="adventure-ticket-label" id="adventureTicketLabel">БИЛЕТ В ВАШЕ БУДУЩЕЕ</div><div class="adventure-ticket-icon" id="adventureTicketIcon">🌙</div><h4 id="adventureTicketTitle"></h4><p id="adventureTicketNote"></p><div class="adventure-ticket-actions"><button class="btn small soft" id="adventureAgain" type="button">Ещё одна идея ✨</button><button class="btn small soft" id="adventureSave" type="button" disabled>Сохранить мечту ♡</button></div></article><div class="slide-footnote">Это не обещания и не воспоминания из прошлого — только три идеи, которые могут однажды стать вашей новой историей. 🤙❤️</div></div></section>'
    replacements={
      '__TIMELINE_HTML__':''.join(timeline_html), '__PHOTO_CARDS__':''.join(photo_cards), '__VIDEO_CARDS__':''.join(video_cards),
      '__QUOTE_SLIDES__':''.join(interleaved_quote_slides), '__ACHIEVEMENTS_HTML__':''.join(achievements_html), '__CALLS_MAP_SLIDE__':_render_calls_slide(), '__ADVENTURES_SLIDE__':adventures_slide, '__SMILE_SLIDE__':'''<section class="slide smile-slide" id="slide-smile" data-title="Мне нужна улыбка"><div class="slide-inner"><div class="section-head"><div class="section-kicker">Маленькая кнопка хорошего настроения</div><h2>Мне нужна улыбка 🧸</h2><p>Иногда достаточно одного маленького сюрприза. Нажми на кнопку — и 🚤 Honda пришлёт тебе что-нибудь доброе.</p></div><div class="smile-stage"><div class="smile-orbit" aria-hidden="true">🧸</div><h3>Один маленький сюрприз — специально для тебя</h3><p class="smile-stage-copy">Каждое нажатие выбирает что-то новое: тёплую открытку, смешную фразу из вашего чата, любимый кадр, маленькую анимацию или слова поддержки.</p><button class="smile-big-button" id="smileGo" type="button"><span aria-hidden="true">💗</span> Мне нужна улыбка <span aria-hidden="true">✨</span></button><div class="smile-types"><span>💌 Милое послание</span><span>😂 Забавная записка</span><span>📸 Фото</span><span>🎀 Анимация</span><span>❤️ Поддержка</span></div><div class="smile-saved-count" id="smileSavedCount">Сохранено улыбок: 0 ♡</div></div><div class="slide-footnote">Послания от Honda написаны специально для этой кнопки. Забавные фразы и поддерживающие слова из чата отмечены автором и датой. ♡</div></div></section>''',
      '__HERO1__':PHOTOS[0]['file'],'__HERO2__':PHOTOS[1]['file'],'__HERO3__':PHOTOS[2]['file'],
      '__PHOTOS_JSON__':json.dumps(PHOTOS,ensure_ascii=False),
      '__VIDEOS_JSON__':json.dumps(VIDEOS,ensure_ascii=False),
      '__QUOTES_JSON__':json.dumps(QUOTE_GROUPS,ensure_ascii=False),
      '__SLIDE_COUNT__':str(8+len(interleaved_quote_slides)+8), '__MENU_ITEMS__':'',
    }
    for token,value in replacements.items(): page=page.replace(token,value)
    return page.encode('utf-8')

class SiteHandler(BaseHTTPRequestHandler):
    server_version='NaSvyazi/9.0'
    def do_GET(self):
        path=unquote(urlparse(self.path).path)
        if path in ('/','/index.html'):
            body=render_page(); self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.send_header('Content-Length',str(len(body))); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(body); return
        allowed={'/media/photos/':MEDIA/'photos','/media/videos/':MEDIA/'videos','/media/posters/':MEDIA/'posters'}
        for prefix,directory in allowed.items():
            if path.startswith(prefix):
                target=(directory/Path(path[len(prefix):]).name).resolve()
                if target.parent==directory.resolve() and target.is_file(): self._send_file(target); return
        self.send_error(404,'Файл не найден')
    def do_HEAD(self):
        path=unquote(urlparse(self.path).path)
        if path in ('/','/index.html'):
            body=render_page(); self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.send_header('Content-Length',str(len(body))); self.end_headers(); return
        allowed={'/media/photos/':MEDIA/'photos','/media/videos/':MEDIA/'videos','/media/posters/':MEDIA/'posters'}
        for prefix,directory in allowed.items():
            if path.startswith(prefix):
                target=(directory/Path(path[len(prefix):]).name).resolve()
                if target.parent==directory.resolve() and target.is_file(): self._send_file(target,True); return
        self.send_error(404,'Файл не найден')
    def _send_file(self,target:Path,head_only=False):
        size=target.stat().st_size; content_type=mimetypes.guess_type(str(target))[0] or 'application/octet-stream'; start,end,status=0,size-1,200
        range_header=self.headers.get('Range')
        if range_header and range_header.startswith('bytes='):
            try:
                left,right=range_header[6:].split(',',1)[0].strip().split('-',1)
                if left: start=int(left); end=int(right) if right else size-1
                else: start=max(0,size-int(right)); end=size-1
                if start<0 or end<start or start>=size: raise ValueError
                end=min(end,size-1); status=206
            except (ValueError,TypeError): self.send_response(416); self.send_header('Content-Range',f'bytes */{size}'); self.end_headers(); return
        length=max(0,end-start+1); self.send_response(status); self.send_header('Content-Type',content_type); self.send_header('Content-Length',str(length)); self.send_header('Accept-Ranges','bytes'); self.send_header('Cache-Control','public, max-age=3600')
        if status==206: self.send_header('Content-Range',f'bytes {start}-{end}/{size}')
        self.end_headers()
        if head_only:return
        with target.open('rb') as f:
            f.seek(start); remaining=length
            while remaining:
                chunk=f.read(min(65536,remaining))
                if not chunk:break
                try:self.wfile.write(chunk)
                except (BrokenPipeError,ConnectionResetError):return
                remaining-=len(chunk)
    def log_message(self,fmt,*args): print('%s - %s'%(self.log_date_time_string(),fmt%args))

if __name__=='__main__':
    host=os.environ.get('HOST','127.0.0.1'); port=int(os.environ.get('PORT','5000'))
    server=ThreadingHTTPServer((host,port),SiteHandler)
    print('\nНА СВЯЗИ — Honda × Связь · версия 9.0'); print(f'Открой сайт в браузере: http://127.0.0.1:{port}')
    try:server.serve_forever()
    except KeyboardInterrupt:print('\nСайт остановлен.')
