#!/usr/bin/env bash
# Short silent previews for the front page, poster stills and share pictures.
set -e
cd "$(dirname "$0")/.."
ff(){ ffmpeg -v error -y -threads 4 "$@"; }
one(){ # film shape loopstart posterAt size [pictures a second]
  ff -ss $3 -t 6 -i media/$1-$2.mp4 -an -vf "scale=$5,fps=${6:-30}" -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p -movflags +faststart loops/$1-$2.mp4
  local jpg="in_color_matrix=bt709:out_color_matrix=bt601:out_range=pc,format=yuvj420p" # stills keep the film's colours
  ff -i loops/$1-$2.mp4 -frames:v 1 -vf "scale=iw:ih:$jpg" -q:v 4 loops/$1-$2.jpg
  local big=1600:-2; [ $2 = upright ] && big=900:-2
  ff -ss $4 -i media/$1-$2.mp4 -frames:v 1 -vf "scale=$big:$jpg" -q:v 4 posters/$1-$2.jpg
}
for a in "sports 0 17.2" "property 8.5 1.2" "travel 20.2 29" "app-advert 15.5 19.4" ; do set -- $a
  one $1 wide $2 $3 768:432 & one $1 upright $2 $3 432:768 & wait
done
one dinner-app wide 5.3 13.2 1152:648 &
one app-dashboard wide 17 26 768:432 &
one finance wide 2 5.1 768:432 &
one app-explainer wide 24.6 28.3 1152:648 &
one otter-phone wide 4 7.9 1152:648 &
one never-panic wide 43 45.5 1152:648 &
one ai-presenter wide 31 9.9 1152:648 &
one city-flat wide 6 17.9 1152:648 24 &
one dental wide 13.6 14.9 1152:648 &
one dental upright 13.6 14.9 432:768 &
one walkthrough wide 10 41 768:432 &
one walkthrough upright 1 11 432:768 &
wait
# lowsun-film is 4:3: its loop is cut to 16:9 for the front page only, its stills are made by hand (see its commit)
for f in sports property travel dinner-app app-advert app-dashboard walkthrough finance app-explainer otter-phone never-panic dental ai-presenter city-flat; do
  ff -i posters/$f-wide.jpg -vf "scale=1200:675,crop=1200:630" -q:v 3 posters/$f-share.jpg
done
