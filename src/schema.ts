import { z } from "zod";
import { zColor } from "@remotion/zod-types";

export const subtitleSchema = z.object({
  text: z.string(),
  /** Басталу уақыты, секундпен */
  from: z.number().min(0),
  /** Аяқталу уақыты, секундпен */
  to: z.number().min(0),
});

export const sceneSchema = z.object({
  /** public/images ішіндегі сурет, мысалы "images/aibek-1.png". Бос болса, тек фон көрсетіледі. */
  image: z.string().optional(),
  /** Сахнаның ұзақтығы, секундпен */
  duration: z.number().positive(),
});

export const shortSchema = z.object({
  /** Видеоның басындағы үлкен тақырып (ілмек) */
  hook: z.string(),
  /** Соңғы кадрдағы шақыру мәтіні */
  cta: z.string(),
  /** Арна атауы немесе логотип мәтіні */
  brand: z.string(),
  accentColor: zColor(),
  backgroundColor: zColor(),
  /** public/audio ішіндегі дауыс файлы (ElevenLabs), мысалы "audio/voice.mp3" */
  voiceover: z.string().optional(),
  /** Фондық музыка */
  music: z.string().optional(),
  musicVolume: z.number().min(0).max(1),
  scenes: z.array(sceneSchema).min(1),
  subtitles: z.array(subtitleSchema),
});

export type ShortProps = z.infer<typeof shortSchema>;
export type Subtitle = z.infer<typeof subtitleSchema>;
