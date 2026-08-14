from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uuid


# 用于创建新项目的请求体
class ItemCreate(BaseModel):
    name: str
    description: str
    price: float


# 用于响应的模型
class ItemResponse(BaseModel):
    id: str
    name: str
    description: str
    price: float


# 创建FastApi实例
app = FastAPI(title="FDE CRUD 服务", version="1.0")

# 内存存储
items_db = []


# 工具函数
def find_item_by_id(item_id: str):
    print(f"[DEBUG] 查找的 ID 原始值: '{item_id}'")          # 看是否有额外空格
    print(f"[DEBUG] 查找的 ID 长度: {len(item_id)}")
    for idx, item in enumerate(items_db):
        print(f"[DEBUG] 第 {idx} 个数据的 ID: '{item['id']}'")
        if item["id"] == item_id:
            print("[DEBUG] 匹配成功！")
            return item
    print("[DEBUG] 未找到匹配项")
    return None


# CRUD接口
# 创建项目
@app.post("/items", response_model=ItemResponse, status_code=201)
async def create_item(item: ItemCreate):
    new_item = {
        "id": str(uuid.uuid4()),
        "name": item.name,
        "description": item.description,
        "price": item.price
    }
    items_db.append(new_item)
    return new_item


# 获取所有项目
@app.get("/items", response_model=List[ItemResponse])
async def read_items():
    return items_db


# 获取单个项目
@app.get("/items/{item_id}", response_model=ItemResponse)
async def read_item(item_id: str):
    item = find_item_by_id(str(item_id))
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


# 更新项目
@app.put("/items/{item_id}", response_model=ItemResponse)
async def update_item(item_id: str, updated: ItemCreate):
    item = find_item_by_id(str(item_id))
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    # 更新字段
    item["name"] = updated.name
    item["description"] = updated.description
    item["price"] = updated.price
    return item


# 删除项目
@app.delete("/items/{item_id}", status_code=204)
async def delete_item(item_id: str):
    item = find_item_by_id(str(item_id))
    if not item:
        raise HTTPException(status_code=400, detail="Item not found")
    items_db.remove(item)
    return


@app.get("/")
async def root():
    return {"message": "Hello FDE! 服务正在运行，请访问 /docs 查看 API 文档。"}
