# ask.sh id...  -> ref/ask/<id>.jpg, small enough to upload
mkdir -p ref/ask; for i in "$@"; do python -c "import sys;from PIL import Image;Image.open('ref/guide/$i.png').convert('RGB').save('ref/ask/$i.jpg',quality=94)"; done; ls -la ref/ask | tail -n +4
