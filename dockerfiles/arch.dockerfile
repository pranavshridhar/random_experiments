FROM archlinux:latest
RUN pacman -Sy --noconfirm gcc
COPY random.cpp /lr.cpp
RUN g++ -o test_rand /lr.cpp
CMD ["./test_rand"]
