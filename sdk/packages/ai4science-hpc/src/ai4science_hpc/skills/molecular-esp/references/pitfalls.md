# ESP 流程实测坑清单（ORCA 4.1 + Multiwfn 3.8 + VMD 1.9.3）

基于对苯二胺（B3LYP-D3(BJ)/def2-TZVP）完整实测。编号与主文档一致。

## ORCA

1. **并行报错 "ORCA has to be called with full pathname"**：ORCA 4.1 并行启动要求主程序
   用完整路径调用。解决：`/abs/path/bin/orca input.inp`。
2. **OpenMPI 并行下 GTOInt 段错误**（`Segmentation fault in GTOInt`）：集群 OpenMPI 与该
   ORCA 构建不兼容。解决：去掉 `%pal nprocs`，单核串行；小分子足够快（16 原子约 27 分钟）。
3. **orca_2mkl 报 `liborca_tools_4_1_0.so` 找不到**：没 source ORCA 的 env.sh（尤其换中心后，
   各中心环境独立）。
4. 作业非零退出时先看 `stderr` + 输出尾部，别盲目重试同一命令。

## Multiwfn

5. **start.sh 是 GUI 包装**（xfce4-terminal），无 DISPLAY 直接报 `cannot open display`。
   解决：直接调二进制 `Multiwfn`（env.sh 已加进 PATH）。
6. **菜单里 `q` 不是万能退出**：功能 12 后处理菜单中 `q` 触发 `forrtl: severe (59)` 崩溃。
   返回上级用 `-1`，退出主程序用 `q`。
7. **功能 5 的 ESP 是选项 12**：`3` 是 Laplacian of electron density。
8. **功能 5 选格点方案后自动开始计算，不要再输 `0`**：`0` 会被后处理菜单解释为
   `Print/visualize all CPs`，触发拓扑分析（极慢且污染后续输入流）。
9. **导出文件名是 `density.cub` / `totesp.cub`**（不是 ESP.cub），Multiwfn 3.8 的 ESP
   总称 totesp。
10. **Medium 格点（约 51.2 万点）ESP 超 15 分钟**（单核可能 25 分钟+，会被 timeout 杀）：
    用 Low（约 13.3 万点）即可；3.8 自动用 LIBRETA 库加速 ESP（日志可见
    `Initializing LIBRETA library`）。
11. 批量输入 `printf '5\n12\n1\n2\nq\n' | Multiwfn file.molden`；结尾 I/O 错误 59 若发生在
    导出之后，文件已生成，可忽略（用 `ls` 确认产物）。
12. `settings.ini` 缺失警告无害。
13. 功能 12 导出 vtx.pdb 格点间距：默认 0.25 Bohr ≈ 1.2 万顶点；0.15 Bohr ≈ 3.3 万顶点。
    细网格更平滑但耗时增加；官方 ESPext.txt 用 0.15。

## VMD

14. **start.sh 同样包了 xfce4-terminal**，无头必须直接 `app/bin/vmd`。
15. 无头运行：`vmd -dispdev text -e script.tcl`；脚本末尾 `quit` 正常退出，不要加 `-eof`
    （会被解析成文件类型参数报错）。
16. **`display` 系命令（projection / resize / rendermode）在无头模式会静默中止脚本**
    （只输出第一行 puts 就 "Exiting normally"）。白底用 `color Display Background white`
    （安全），`display resize` 无效且危险。
17. **无头渲染分辨率固定 669×834**（display resize 不生效），大图在后处理阶段 PIL 2×/3×。
18. **OSPRay 渲染器只支持 spheres/cylinders**：Points、Isosurface、Volume 全部静默丢失
    （日志 `#osp: creating 'spheres' geometry, #spheres = 0`）。Points 可用极小半径 CPK
    球（`CPK 0.04 0.0`）替代；等值面必须走 Tachyon 文本场景（见 20）。
19. **`render snapshot` 在无头模式输出 18 字节空文件**，不可用。
20. **`render TachyonInternal` 产出二进制场景，外部 tachyon 0.99.1 解析失败**。必须用
    `render Tachyon xxx.dat` 产出文本场景。
21. **`mol addfile` 不会自动创建新 rep**：加载 volume 后 rep 数仍是 1，直接
    `mol modstyle 1 0 Isosurface` 静默失败（`Illegal molecule specification '1'`）。
    必须先 `mol addrep 0`。
22. **rep 命令参数顺序是 `repid molid`**（`mol modstyle 1 0 ...`），与
    `mol scaleminmax molid repid lo hi` 不同。写反报 `Illegal molecule specification`。
23. **B 因子着色方法名是 `Beta`**，不是 `BFactor`。
24. **vtx.pdb 加载必须 `autobond off`**：表面顶点间距近，自动成键触发
    `Exceeded maximum number of bonds (12)` 海量报错。
25. **OSPRay 输出格式与扩展名无关**：写 `.png` 也输出 TGA。统一用 `.tga` 后缀再转 PNG。
26. 半透明：`material change opacity EdgyGlass 0.45` + `mol modmaterial rep molid EdgyGlass`；
    0.70 偏实、0.45 通透（推荐）、0.30 太虚。
27. 色阶：`mol scaleminmax molid repid lo hi`；rep 未建好会报
    `Unable to set color range for this rep`——先解决 21。

## 后处理与交付

28. **PNG 带异常 metadata 会导致部分查看器/网页加载不出来**（文件完好、PIL 可开，但
    "图片加载不出来"）。解决：`Image.open → load → convert("RGB") → save(optimize=True)`
    干净重存，验证 `img.info` 为空。
29. **色标范围**：官方 ESPpt 默认 ±50 kcal/mol，弱极性分子（对苯二胺实际 ≈ ±30）
    对比度太低。等值面版按 ±0.03 a.u.（±18.8 kcal/mol）；1 a.u. = 627.5 kcal/mol。
30. **色标合成**：matplotlib 生成 bwr 色条（与 VMD BWR 同构），透明 PNG，PIL paste 到
    右侧；不要用 VMD 内建色标（无头下不可控）。
