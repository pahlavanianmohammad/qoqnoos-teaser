# The whole build, in order.  `make` stops at the first stage that disagrees.
#
#   make            build everything
#   make check      verify the existing master without rebuilding
#   make clean      remove build/ only (never renders/)

PY ?= python

.PHONY: all check clean vo timeline phoenix render mix mux

all: vo timeline phoenix render mix mux

vo:
	$(PY) pipeline/s1_split_vo.py

timeline: vo
	$(PY) pipeline/s2_timeline.py

phoenix:
	$(PY) pipeline/tools/phoenix_scene.py

render: timeline phoenix
	$(PY) pipeline/s3_render.py

mix: vo timeline
	$(PY) pipeline/s4_mix.py

mux: render mix
	$(PY) pipeline/s5_concat_mux.py

check:
	ffprobe -v error -count_frames -select_streams v:0 \
	  -show_entries stream=nb_read_frames,r_frame_rate -of csv=p=0 \
	  renders/qoqnoos-teaser.mp4
	ffmpeg -hide_banner -i renders/qoqnoos-teaser.mp4 \
	  -af loudnorm=print_format=json -f null - 2>&1 | grep input_

clean:
	rm -rf build