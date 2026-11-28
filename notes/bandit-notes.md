level 0: cat readme
level 1: cat ./- (dấu - bị hiểu là stdin, ./ để chỉ rõ tên file)
level 2: cat ./"--spaces in this filename--" (tên có khoảng trắng cần ngoặc kép; tên bắt đầu bằng - thì cần dùng ./)
level 3: ls -a (để list ra các file ẩn - bắt đầu từ . ..), sau đó cat ./"...Hiding-From-You"
level 4: file ./* (để xem định dạng các file, file cần tìm có định dạng ASCII TEXT), sau đó cat ./-file07
