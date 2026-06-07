# 找不到项目文件夹时怎么办

如果你运行：

```bash
cd ~/Downloads/jesse
./start.command
```

却看到：

```text
cd: no such file or directory: /Users/daiqiang/Downloads/jesse
zsh: no such file or directory: ./start.command
```

意思是：你的 Mac 上 **没有** `/Users/daiqiang/Downloads/jesse` 这个文件夹，所以后面的 `./start.command` 也找不到。

## 最简单方案：用独立一键演示文件

项目根目录提供了一个独立文件：

```text
JesseQuantDemo.command
```

它不需要你知道项目路径，也不需要先安装依赖。把这个文件放到桌面后，直接双击即可运行一个美股量化回测演示。

如果 macOS 阻止运行，请右键点击 `JesseQuantDemo.command`，选择“打开”，再确认。

## 如果你已经下载了整个项目

先用 Finder 找到项目文件夹，确认里面能看到这些文件：

```text
README.md
start.command
JesseQuantDemo.command
src/
examples/
```

然后有两种运行方式：

1. 双击 `start.command`。
2. 或者把项目文件夹拖进 Terminal，前面加 `cd `，进入后运行：

```bash
./start.command
```

## 用终端搜索项目

你也可以在终端搜索 `start.command` 在哪里：

```bash
find ~/Downloads ~/Desktop ~/Documents -name start.command -print
```

如果命令输出类似：

```text
/Users/daiqiang/Desktop/jesse/start.command
```

就运行：

```bash
cd /Users/daiqiang/Desktop/jesse
./start.command
```
