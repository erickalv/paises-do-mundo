// Rewrites only the fill shapes (hist/f<year>.bin) of the old maps from data/android/fill_<year>.geojson, without the hour-long
// build: node refill.mjs OUTDIR YEAR... (after fill_overlay.py; the units must come from the same hist_overlay.py run as the
// assets already in OUTDIR). Same code as build-android-assets.mjs, then packed like pack-assets.mjs does.
import fs from "fs";
import { fillBin } from "./fill-bin.mjs";
import { packFill } from "./pack-assets.mjs";
const [OUT, ...years] = process.argv.slice(2);
for (const y of years) {
  const { buf, nv, ni, nc } = fillBin(JSON.parse(fs.readFileSync(`data/android/fill_${y}.geojson`, "utf8")));
  const file = `${OUT}/hist/f${y}.bin`;
  fs.writeFileSync(file, buf);
  packFill(file);
  console.log("fill", y, "vertices", nv, "triangles", ni / 3, "chunks", nc, (fs.statSync(file).size / 1048576).toFixed(2), "MB");
}
