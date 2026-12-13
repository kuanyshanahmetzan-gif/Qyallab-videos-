import { loadFont } from "@remotion/fonts";
import { staticFile } from "remotion";

// Шрифт жобаның ішінде сақталған (public/fonts), интернетсіз де жұмыс істейді.
// Montserrat қазақ әріптерін (Ә, Ғ, Қ, Ң, Ө, Ұ, Ү, Һ, І) толық қолдайды.
export const fontFamily = "Montserrat";

loadFont({
  family: fontFamily,
  url: staticFile("fonts/Montserrat-Variable.ttf"),
  weight: "100 900",
});
