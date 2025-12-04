# Rust 程序设计语言（2024 edition）简体中文版.epub

原始中文翻译项目[https://github.com/KaiserY/trpl-zh-cn/tree/main](https://github.com/KaiserY/trpl-zh-cn/tree/main)

简体中文译本可以在 [https://kaisery.github.io/trpl-zh-cn/](https://kaisery.github.io/trpl-zh-cn/) 在线阅读

英文原始项目：[https://github.com/rust-lang/book](https://github.com/rust-lang/book)


使用[mdbook](https://github.com/rust-lang/mdBook)和[mdbook-epub](https://github.com/rust-lang/mdBook/tree/main/mdbook-epub)构建生成epub文件

在 `book.toml` 文件中配置 `[output.markdown]` 先生成预处理过的markdown文件，以解决 `{{ #playground }}`、`{{ #include }}`、`{{ #rustdoc_include }} `引用问题

如果直接使用 `mdbook build` 命令生成epub文件，还需要考虑兼容性问题，截至发文 `MDBook epub utility 0.4.51` 不支持最新的`mdbook`需要将 `mdbook` 降级到 `0.4.52` 版本，但是会导致出现如下问题：

```rust
use std::io;
#
# fn main() {
# println!("Guess the number!");
#
# println!("Please input your guess.");
#
# let mut guess = String::new();
#
# io::stdin()
# .read_line(&mut guess)
# .expect("Failed to read line");
#
# println!("You guessed: {guess}");
# }
```

在 mdbook 和 Rust 的官方文档中，以 # 开头的代码行具有特殊的含义：凡是在 `rust代码块中以#` 开头的行，`mdbook` 会在最终渲染的输出（HTML 或 EPUB）中将它们隐藏起来,但是在markdown文件中无法隐藏。会被认为是代码块的行，不会被隐藏。所以需要先使用`mdbook`生成预处理过的markdown文件，再使用 编写的python脚本将带有 `#` 的行删除达到相同效果，替换原有 `src` 中的文件，再使用`mdbook-epub -s` 构建epub文件
