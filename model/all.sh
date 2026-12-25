BL="/c/Program Files/Blender Foundation/Blender 4.5/blender.exe"
"$BL" -b --factory-startup -P model/shoot.py -- geo 2>&1 | grep verts
for q in a1 c2 b1 a0 b2 b3 c1 d a2 c0 b4 c3; do s=$(date +%s); "$BL" -b --factory-startup -P model/shoot.py -- $q 2>&1 | grep -E "Error|line "; echo "$q $(( $(date +%s)-s ))s"; done
