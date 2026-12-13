# ҚиялLab видеолары (Remotion)

ҚиялLab арнасына арналған TikTok/Shorts видеолары (1080×1920, 30 fps). Иесімен **қазақ тілінде** сөйлес.

## Құрылымы
- `src/QiyalLabShort.tsx`: негізгі шаблон. Уақыт сызығы: ілмек-тақырып (2 с) → сахналар → шақыру/CTA (2.5 с).
- `src/schema.ts`: видео параметрлері (zod). Жаңа параметр қоссаң, осы жерге де қос.
- `src/components/`: Hook, Scene, Subtitles, Cta, Brand.
- `src/episodes/*.json`: әр бөлімнің мәтіні, суреттері, дауысы, субтитрлері. `example.json` үлгі ретінде тұр.
- `public/images`, `public/audio`: суреттер мен дауыс файлдары. `public/fonts`: Montserrat (қазақ әріптерін қолдайды).

## Жаңа бөлім жасау
1. `src/episodes/<атауы>.json` файлын `example.json` үлгісімен жаса.
2. Суреттер: Айбек пен басқа кейіпкерлерді `qiyallab-aibek` скилі арқылы жаса да, `public/images/<атауы>/` ішіне сал.
3. Дауыс: ElevenLabs арқылы жаса да, `public/audio/<атауы>.mp3` ішіне сал. Субтитр уақыттарын `creative_transcribe_audio` арқылы ал.
4. Субтитр уақыттары видеоның ең басынан бастап есептеледі (дауыс та 0 секундтан басталады).
5. Рендер: `npm run episode -- <атауы>`. Нәтиже `out/<атауы>.mp4` файлына шығады (out/ git-ке кірмейді).
6. Тексеру: `npx tsc --noEmit`. Кадрды қарау үшін: `npx remotion still QiyalLabShort out/frame.png --frame=60 --props=src/episodes/<атауы>.json`.

## Ескертулер
- Бұлт сессиясында `remotion.media` жабық. Сондықтан `remotion.config.ts` `/opt/pw-browsers` ішіндегі headless Chromium-ды қолданады. Ол браузер интернеттен шрифт жүктей алмайды, сондықтан шрифттер мен ассеттер тек жоба ішінде (`public/`) болуы керек.
- Субтитрлер TikTok батырмалары жаппауы үшін экранның төменгі 28%-ынан жоғары тұрады.
- Remotion кодын жазғанда `.claude/skills/remotion-*` скилдерін пайдалан.
- Үлкен видео файлдарын git-ке жіберме.
