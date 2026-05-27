""" 
    Input: Lựa chọn menu, Tên bài hát, Vị trí index
    Output: Danh sách bài hát hiện tại, Thông báo thêm/xóa thành công, Danh sách sau khi sắp xếp, 3 bài hát đầu tiên, Thông báo lỗi khi dữ liệu không hợp lệ
    Cấu trúc dữ liệu
    Sử dụng List để lưu playlist: Mỗi phần tử trong list là tên bài hát
    Các phương thức List sử dụng: append(), insert(), remove(), pop(), sort(), len()
 """

playlist = []

while True:

    print("\n======== MENU QUẢN LÝ DANH SÁCH PHÁT ========")

    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát chương trình")


    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1":

        print("\n--- THÊM BÀI HÁT ---")

        print("1. Thêm vào cuối danh sách")
        print("2. Chèn vào vị trí cụ thể")

        sub_choice = input("Nhập lựa chọn: ")
        if sub_choice == "1":

            song_name = input("Nhập tên bài hát: ")

            playlist.append(song_name)

            print("\nThêm bài hát thành công.")
            print(f"Tổng số bài hát hiện tại: {len(playlist)}")

        elif sub_choice == "2":

            song_name = input("Nhập tên bài hát: ")

            position = input("Nhập vị trí muốn chèn: ")

            if position.isdigit():

                position = int(position)

                if position >= 0 and position <= len(playlist):

                    playlist.insert(position, song_name)

                    print("\nChèn bài hát thành công.")
                    print(f"Tổng số bài hát hiện tại: {len(playlist)}")

                else:
                    print("\nVị trí không hợp lệ.")

            else:
                print("\nVị trí phải là số nguyên.")

        else:
            print("\nLựa chọn không hợp lệ.")

    elif choice == "2":

        if len(playlist) == 0:

            print("\nDanh sách phát hiện đang trống")

        else:

            print("\n--- DANH SÁCH PHÁT ---")

            for i in range(len(playlist)):

                print(f"{i + 1}. {playlist[i]}")

            print(f"\nTổng số bài hát: {len(playlist)}")

    elif choice == "3":

        if len(playlist) == 0:

            print("\nDanh sách phát hiện đang trống!")

        else:

            print("\n--- XÓA BÀI HÁT ---")

            print("1. Xóa theo tên bài hát")
            print("2. Xóa theo số thứ tự")

            sub_choice = input("Nhập lựa chọn: ")

            if sub_choice == "1":

                song_name = input("Nhập tên bài hát cần xóa: ")

                if song_name in playlist:

                    playlist.remove(song_name)

                    print(f"\nĐã xóa bài hát '{song_name}' khỏi danh sách.")

                else:
                    print("\nKhông tìm thấy bài hát trong danh sách.")

            elif sub_choice == "2":

                position = input("Nhập số thứ tự cần xóa: ")

                if position.isdigit():

                    position = int(position)

                    if position > 0 and position <= len(playlist):

                        deleted_song = playlist.pop(position - 1)

                        print(
                            f"\nĐã xóa bài hát '{deleted_song}' khỏi danh sách."
                        )

                    else:
                        print("\nSố thứ tự không hợp lệ.")

                else:
                    print("\nSố thứ tự phải là số nguyên.")

            else:
                print("\nLựa chọn không hợp lệ.")

    elif choice == "4":

        if len(playlist) == 0:

            print("\nDanh sách phát hiện đang trống!")

        else:

            print("\n--- SẮP XẾP VÀ TRÍCH XUẤT ---")

            print("1. Sắp xếp theo bảng chữ cái A-Z")
            print("2. Hiển thị 3 bài hát đầu tiên")

            sub_choice = input("Nhập lựa chọn: ")

            if sub_choice == "1":

                playlist.sort()

                print("\n--- DANH SÁCH SAU KHI SẮP XẾP ---")

                for i in range(len(playlist)):

                    print(f"{i + 1}. {playlist[i]}")

            elif sub_choice == "2":

                print("\n--- 3 BÀI HÁT ĐẦU TIÊN ---")

                for i in range(len(playlist)):

                    if i < 3:

                        print(f"{i + 1}. {playlist[i]}")

            else:
                print("\nLựa chọn không hợp lệ.")

    elif choice == "5":
        print("Tạm biệt!")
        break

    else:

        print("\nLựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")