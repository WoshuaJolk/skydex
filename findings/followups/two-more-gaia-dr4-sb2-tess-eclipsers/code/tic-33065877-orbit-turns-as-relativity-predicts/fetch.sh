# star g = TIC 33065877, h = TIC 352400180
get(){ mkdir -p tc$1; seq=$(curl -s -m 60 "https://mast.stsci.edu/tesscut/api/v0.1/sector?ra=$2&dec=$3" | grep -o '"sector": *"[0-9]*"' | grep -o '[0-9]*' | sed 's/^0*//'); echo $1 $seq
printf '%s\n' $seq | xargs -P 6 -I{} sh -c 'for k in 1 2 3; do curl -sL -m 38 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra='$2'&dec='$3'&y=9&x=9&units=px&sector={}" -o tc'$1'/{}.zip && python3 -I -m zipfile -e tc'$1'/{}.zip tc'$1'/s{} 2>/dev/null && rm tc'$1'/{}.zip && break; done'; }
get g 88.612134 -27.113713 & get h 301.123660 -68.709911 & wait
