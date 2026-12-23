todos = [
    {"title": "レポートを提出する", "completed": False, "priority": "高"},
    {"title": "教科書を返却する", "completed": True, "priority": "中"},
]


def show_todos():
    print("TODO一覧")
    print("状態と優先度：高・中・低／[完了]は完了済み")

    print(f"すべてのTODO（{len(todos)}件）")
    for todo in todos:
        status = " [完了]" if todo["completed"] else ""
        print(f'- {todo["title"]} [{todo["priority"]}]{status}')


show_todos()