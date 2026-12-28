# low-resolution building blocks: metal-free star, + carbon, + calcium, + all other metals, for the Sloan and LAMOST candidates
using Korg, NPZ, Printf
chf=ARGS[1]; out=ARGS[2]; mkpath(out)  # first argument: CH line list of Masseron et al. (2014), second: output folder
ll=[l for l in Korg.get_VALD_solar_linelist() if 3790e-8<l.wl<8700e-8 && l.species!=Korg.Species("CH")]
for s in eachline(chf)
  length(s)<60 && continue
  w=parse(Float64,s[1:10])*10; (4150<w<4460) || continue
  f=split(s[60:end]); occursin("12",s[60:75]) || continue; occursin("900",s[60:end]) && continue
  e1=abs(parse(Float64,s[23:32])); e2=abs(parse(Float64,s[38:48])); gf=parse(Float64,s[11:17])
  push!(ll,Korg.Line(Korg.air_to_vacuum(w*1e-8),gf,Korg.Species("CH"),min(e1,e2)*1.239841984e-4,1e9))
end
sort!(ll,by=l->l.wl); println(length(ll)," CH ",count(l->l.species==Korg.Species("CH"),ll))
mets=["Na","Mg","Al","Si","Ti","Cr","Mn","Fe","Co","Ni","Sr","Ba","Sc"]
W=Dict("none"=>[(3800.,5420.),(5870.,5910.),(6460.,6670.),(8480.,8690.)],"M"=>[(3800.,5420.),(5870.,5910.)],"C"=>[(4160.,4450.)],"Ca"=>[(3910.,3990.),(4215.,4240.),(8480.,8690.)])
V=Dict("none"=>[0.],"M"=>-5.:0.5:-2.,"C"=>-3.:0.5:-0.5,"Ca"=>-5.5:0.5:-2.5)
J=[(T,g,e,v) for (T,g) in [(5000,2.),(5250,2.5),(5500,3.),(5750,3.5),(6000,3.5),(6250,4.),(6500,4.),(5750,4.5),(5250,4.5),(6250,4.5),(5000,4.5),(6000,4.5)] for e in ("none","Ca","C","M") for v in V[e]]
println(length(J)); t0=time()
Threads.@threads :greedy for (T,g,e,v) in J
  o=@sprintf("%s/%d_%.1f_%s_%.1f.npz",out,T,g,e,v); isfile(o) && continue
  d= e=="none" ? Dict{String,Float64}() : e=="M" ? Dict(m=>v+(m in("Mg","Si","Ti") ? .4 : m=="Al" ? -.6 : 0.) for m in mets) : Dict(e=>v)
  atm=Korg.interpolate_marcs(float(T),g,Korg.format_A_X(-4.,-3.6)); A=Korg.format_A_X(-9.,-9.,d)
  L=[Korg.synthesize(atm,ll,A,(a,b,0.05),vmic=(g<3 ? 2. : 1.5);electron_number_density_warn_threshold=Inf) for (a,b) in W[e]]
  npzwrite(o,Dict("w"=>vcat([s.wavelengths for s in L]...),"f"=>vcat([s.flux for s in L]...)./1e13)); println(o," ",round(time()-t0)); flush(stdout)
end
println("done")
