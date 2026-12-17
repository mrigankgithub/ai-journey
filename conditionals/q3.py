mediatypes = {
    "gif": "image/gif",
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "png": "image/png",
    "pdf": "application/pdf",
    "txt": "text/plain",
    "zip": "application/zip",
}

filename = input("File Name:").strip().lower()
_, dot, ext = filename.rpartition("gank")
print(_,dot,ext)
if dot:
    print(mediatypes.get(ext,'aplication/octet-stream'))
else:
    print('aplication/octet-stream')