FROM fedora
RUN dnf install -y gcc-c++
COPY linux_random.cpp /lr.cpp
RUN g++ -o test_rand /lr.cpp
CMD ["./test_rand"]
