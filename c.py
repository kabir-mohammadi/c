"""
    c.py the bast way to print color text
    you can print beautiful text very easy

    example:
        print(f"{c.red} Afghanistan {c.end}")
        - c.red : bold
        - c.tred: tick
        - c.pred: point 
        - c.ired: italic
        - c.ured: underline
        
        # with background
        - bg<r, g, b, p, l, w>_<re, gr, bl, pi, lb, wh, ye>
        example:
            print(f"{c.bgr_wh} Afghan {c.end}") # background red text color white


"""
end = "\033[0;39;49m"

red = "\033[1;31m"
green = "\033[1;32m"
yellow = "\033[1;33m"
blue = "\033[1;34m"
pink = "\033[1;35m"
lightblue = "\033[1;36m"
white = "\033[1;37m"

tred = "\033[2;31m"
tgreen = "\033[2;32m"
tyellow = "\033[2;33m"
tblue = "\033[2;34m"
tpink = "\033[2;35m"
tlightblue = "\033[2;36m"
twhite = "\033[2;37m"

ired = "\033[3;31m"
igreen = "\033[3;32m"
iyellow = "\033[3;33m"
iblue = "\033[3;34m"
ipink = "\033[3;35m"
ilightblue = "\033[3;36m"
iwhite = "\033[3;37m"

ured = "\033[4;31m"
ugreen = "\033[4;32m"
uyellow = "\033[4;33m"
ublue = "\033[4;34m"
upink = "\033[4;35m"
ulightblue = "\033[4;36m"
uwhite = "\033[4;37m"

pred = "\033[5;31m"
pgreen = "\033[5;32m"
pyellow = "\033[5;33m"
pblue = "\033[5;34m"
ppink = "\033[5;35m"
plightblue = "\033[5;36m"
pwhite = "\033[5;37m"

bgr_wh = "\033[1;41;37m"
bgg_wh = "\033[1;42;37m"
bgy_wh = "\033[1;43;37m"
bgb_wh = "\033[1;44;37m"
bgp_wh = "\033[1;45;37m"
bgl_wh = "\033[1;46;37m"
bgw_wh = "\033[1;47;37m"

bgr_gr = "\033[1;41;32m"
bgg_gr = "\033[1;42;32m"
bgy_gr = "\033[1;43;32m"
bgb_gr = "\033[1;44;32m"
bgp_gr = "\033[1;45;32m"
bgl_gr = "\033[1;46;32m"
bgw_gr = "\033[1;47;32m"

bgr_re = "\033[1;41;31m"
bgg_re = "\033[1;42;31m"
bgy_re = "\033[1;43;31m"
bgb_re = "\033[1;44;31m"
bgp_re = "\033[1;45;31m"
bgl_re = "\033[1;46;31m"
bgw_re = "\033[1;47;31m"

bgr_ye = "\033[1;41;33m"
bgg_ye = "\033[1;42;33m"
bgy_ye = "\033[1;43;33m"
bgb_ye = "\033[1;44;33m"
bgp_ye = "\033[1;45;33m"
bgl_ye = "\033[1;46;33m"
bgw_ye = "\033[1;47;33m"

bgr_bl = "\033[1;41;34m"
bgg_bl = "\033[1;42;34m"
bgy_bl = "\033[1;43;34m"
bgb_bl = "\033[1;44;34m"
bgp_bl = "\033[1;45;34m"
bgl_bl = "\033[1;46;34m"
bgw_bl = "\033[1;47;34m"

bgr_pi = "\033[1;41;35m"
bgg_pi = "\033[1;42;35m"
bgy_pi = "\033[1;43;35m"
bgb_pi = "\033[1;44;35m"
bgp_pi = "\033[1;45;35m"
bgl_pi = "\033[1;46;35m"
bgw_pi = "\033[1;47;35m"

bgr_lb = "\033[1;41;36m"
bgg_lb = "\033[1;42;36m"
bgy_lb = "\033[1;43;36m"
bgb_lb = "\033[1;44;36m"
bgp_lb = "\033[1;45;36m"
bgl_lb = "\033[1;46;36m"
bgw_lb = "\033[1;47;36m"

