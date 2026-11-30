level 0: cat readme
level 1: cat ./- (dấu - bị hiểu là stdin, ./ để chỉ rõ tên file)
level 2: cat ./"--spaces in this filename--" (tên có khoảng trắng cần ngoặc kép; tên bắt đầu bằng - thì cần dùng ./)
level 3: ls -a (để list ra các file ẩn - bắt đầu từ . ..), sau đó cat ./"...Hiding-From-You"
level 4: file ./* (để xem định dạng các file, file cần tìm có định dạng ASCII TEXT), sau đó cat ./-file07
level 5: find . -type f -size 1033c ! -executable (đứng ở thư mục hiện tại, tìm file, kích cỡ 1033 byte, không thực thi được), sau đó cat file vừa tìm được
level 6: do file mật khẩu ở đâu đó trên máy chủ nên phải duyệt từ gốc
        find / -user bandit7 -group bandit6 -size 33c 2>/dev/null
        vì xuất hiện rất nhiều thông báo lỗi khi find nên 2>/dev/null xuất hiện để lọc những dòng không báo lỗi
        sau đó cat file vừa tìm được
level 7: grep millionth data.txt (grep giống ctrl + F: in ra các dòng chứa kết quả cần tìm, dòng kết quả
            sẽ có chữ millionth rồi đến password)
level 8: sort data.txt | uniq -u
        (sort data.txt sẽ xếp các dòng giống nhau ở cạnh nhau, kết quả sau khi sort sẽ thành đầu vào của
        uniq -u: giữ dòng không bị lặp, uniq chỉ so những dòng liền kề nên phải sort trước khi dùng uniq -u)
level 9: strings data.txt | grep "=="
        (strings sẽ nhặt ra những chữ đọc được trong data.txt, grep "==" sẽ lọc ra những dòng có dấu "==")