# 바뀐 장만 갈아 끼워 1080p 영상으로: join.sh <원본 mp4> <바뀐 그림 폴더> <나올 이름(확장자 없이)> [crf]
set -e; T=$(mktemp -d); ffmpeg -v error $PRE -i $1 $FIL -fps_mode passthrough $T/%05d.png; n=$(ls $T | wc -l)
for i in $(seq 0 $((n-1))); do f=$2/$(printf %05d $i).png; [ -f $f ] && ln -sf $(realpath $f) $T/$(printf %05d $((i+1))).png || true; done
R=$(ffprobe -v error -select_streams v -show_entries stream=r_frame_rate -of csv=p=0 $1)
ffmpeg -v error -y -framerate $R -i $T/%05d.png -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf ${4:-23} -maxrate 3000k -bufsize 6000k -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart $3.mp4
ffmpeg -v error -y -i $T/00001.png -q:v 3 $3.jpg; echo $3 $n $R $(stat -c %s $3.mp4); rm -rf $T
