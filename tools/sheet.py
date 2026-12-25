import sys; from PIL import Image
o,c,w,*f=sys.argv[1:]; c=int(c); w=int(w); im=[Image.open(x).convert('RGB') for x in f]; h=int(w*im[0].height/im[0].width); S=Image.new('RGB',(c*w,h*-(-len(im)//c)))
for i,x in enumerate(im): S.paste(x.resize((w,h),Image.LANCZOS),(i%c*w,i//c*h))
S.save(o,quality=88)
