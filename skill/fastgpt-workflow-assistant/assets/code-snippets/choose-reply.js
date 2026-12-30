// 本地示例只选择回复，不发出网络请求。失败时不向用户回显异常内容。
async function main({ params = {} } = {}) {
  const { answer, supportContact } = params;
  const text = typeof answer === "string" ? answer.trim() : "";
  const markers = ["暂无", "未找到", "不知道", "无法", "出错", "error", "nan", "null", "undefined"];
  const incomplete = markers.some(word => text.toLowerCase().startsWith(word))
    || /[{]{2}[^}]+[}]{2}/.test(text);
  if (text.length >= 10 && !incomplete) {
    return { retry: false, finalText: answer };
  }
  const channel = typeof supportContact === "string" && supportContact.trim();
  return {
    retry: true,
    finalText: "还缺少可核实的信息，请补充具体条件，或联系" + (channel || "人工支持") + "。"
  };
}
