# 🌌 Stanley AI 智慧大腦平台 (Stanley AI Platform)

> **次世代本機端 RAG 智慧知識庫檢索系統 × 3D 空間與棧板裝載模擬平台**  
> Next-Generation Local RAG Knowledge Engine & Interactive 3D Holographic Simulation Platform.

---

## 🌟 核心功能特色 (Features)

### 1. 🌐 3D 全息互動首頁 (3D Holographic Core)
- 基於 **Three.js** 與 **WebGL** 原生渲染技術，無需下載額外 3D 模型檔。
- 具備 360° 滑鼠拖曳旋轉、縮放視角的全息物流複合體（堆高機、運輸貨車、工程工作站、全息懸浮光球與 2D 資訊標籤）。

### 2. 💬 本地端隱私 AI 智能問答 (Local RAG Chat Assistant)
- **100% 離線隱私保護**：採用 **PyTorch + Hugging Face Transformers** 本地大模型推理 (`Qwen/Qwen2.5-1.5B-Instruct`) 與多語言向量嵌入 (`sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`)。
- **即時文字串流**：支援逐字打字機效果 (`TextIteratorStreamer` + `st.write_stream`)。
- **精準引用來源**：每次回答均附帶可折疊的參考文獻來源與內文摘要抽屜。

### 3. 📦 3D 空間與棧板計算器 (3D Space & Pallet Simulator)
- **即時幾何計算**：輸入商品長寬高，即時換算單件體積 ($m^3$ 與 $L$)。
- **多容器支援**：可切換 **Pallet (棧板)** 或 **Storage Room (倉庫儲藏室)** 規格。
- **最大容量公式運算**：自動計算正交排列下的理論最大裝載量與空間利用率。
- **3D 即時裝載視覺化**：自訂裝載數量或點擊「填滿最大量」，3D 視窗即時動態堆疊排列紙箱，支援 360° 旋轉檢視。

### 4. 📝 知識庫文檔編輯器 (Document Knowledge Editor)
- **自訂分類子資料夾**：支援深層分類結構（如 `汽車/國產`、`倉儲物流`）。
- **豐富文字排版樣式工具箱 (Rich Typography Toolbar)**：
  - 字體大小（小標註至頂級大標題）
  - 字體顏色（科技藍、雪白、翡翠綠、暖橙、炫彩紫、薔薇紅等或自選調色盤）
  - 字體粗細（400 ~ 900）
  - 字體底線裝飾
  - 字體背景高亮色（螢光黃高亮、科技藍微光、翡翠綠徽章、警示紅等）
- **即時排版渲染預覽**：所見即所得，支援 Markdown 與 inline HTML 樣式。
- **即時增量同步 ChromaDB**：存檔同時呼叫 `ingest_single_file`，毫秒級完成向量化，對話助手免重啟立即查得到。
- **目錄樹瀏覽器 (Directory Tree Browser)**：清楚檢視 `resource/` 下所有分類檔案與大小，支援一鍵載入與刪除。
- **無限層級子資料夾遞迴搜尋**：全系統採用 `rglob("*")`，不限子目錄深度自動檢索。

---

## 🛠️ 技術架構 (Tech Stack)

| 組件 | 技術 / 框架 | 說明 |
| :--- | :--- | :--- |
| **語言** | Python 3.10+ (建議 3.13) | 核心開發語言 |
| **Web 前端框架** | Streamlit | 現代化多頁面儀表板與互動介面 |
| **3D 視覺渲染** | Three.js (WebGL) | 輕量化、零外部資源依賴之 3D 場景與堆疊模擬 |
| **RAG 編排框架** | LangChain | 文檔切片、檢索器建立與 Prompt 鏈結 |
| **深度學習框架** | PyTorch (`torch`) | 本地張量運算與 CPU / CUDA 推論引擎 |
| **本地大模型** | Hugging Face (`Qwen/Qwen2.5-1.5B-Instruct`) | 支援繁體中文與英文之輕量化本地問答模型 |
| **向量嵌入模型** | Hugging Face (`paraphrase-multilingual-MiniLM-L12-v2`) | 多語言語意空間高維度向量表徵 |
| **向量資料庫** | ChromaDB | 本地持久化嵌入向量索引數據庫 |

---

## 📁 專案目錄結構 (Directory Tree)

```
AI/
├── components/                           # Web UI 3D 視覺組件
│   ├── hero_3d.py                        # Three.js 全息物流複合體
│   └── pallet_3d.py                      # Three.js 棧板與空間裝載堆疊模擬器
├── resource/                             # 知識庫文檔放置目錄 (已加入 .gitignore 保障隱私，不進行版本控制)
│   └── (於本機存放您的 .txt / .md 私有知識文檔，支援任意分類子目錄)
├── chroma_langchain_db/                  # ChromaDB 本地向量資料庫持久化目錄 (執行 ingest.py 後自動生成，已加入 .gitignore)
├── plan/                                 # 內部規劃與開發進程紀錄 (已加入 .gitignore，不進行版本控制)
├── venv/                                 # Python 虛擬環境 (已加入 .gitignore)
├── config.py                             # 全域集中設定檔 (路徑、模型、文字切片與生成參數)
├── llm.py                                # PyTorch + Hugging Face 模型載入與串流生成模組
├── ingest.py                             # 遞迴文檔切片與 ChromaDB 向量化管道
├── retriever.py                          # 向量庫查詢介面與 HuggingFaceEmbeddings 初始化
├── vector.py                             # 相容性橋接模組 (委派至 retriever.py)
├── main.py                               # 終端機互動式問答命令列介面 (CLI)
├── app.py                                # Streamlit 多頁面 Web 應用程式
├── requirements.txt                      # 專案 Python 相依套件清單
└── README.md                             # 專案說明文件
```

---

## ⚡ 快速啟動速查表 (Quick Cheat Sheet)

若已完成首次安裝（虛擬環境與套件皆已就緒），日常啟動只需執行以下指令：

| 動作 (Action) | Windows PowerShell 指令 | 說明 |
| :--- | :--- | :--- |
| **啟用虛擬環境** | `.\venv\Scripts\Activate.ps1` | 成功後提示字元前方會顯示 `(venv)` |
| **啟動 Web 平台 (推薦)** | `streamlit run app.py` | 自動開啟 `http://localhost:8501` |
| **啟動終端問答 (CLI)** | `python main.py` | 在終端機中進行即時問答（輸入 `q` 離開） |
| **重建向量資料庫** | `python ingest.py --rebuild` | 手動增刪 `resource/` 檔案後執行 |
| **退出虛擬環境** | `deactivate` | 離開 Python 虛擬環境 |

---

## 🚀 完整安裝與啟動指南 (Startup Guide)

### 1. 環境需求 (Prerequisites)
- **Python 3.10–3.13**（Windows 建議使用 Python 3.13）
- **無需安裝 Ollama**：模型會於首次執行時透過 Hugging Face (`transformers` / `sentence-transformers`) 自動下載並快取於本機。

### 2. 建立並啟用 Python 虛擬環境
切換至專案根目錄後建立虛擬環境：
```powershell
# Windows 建議指定 Python 3.13 建立虛擬環境
py -3.13 -m venv venv
```

啟用虛擬環境：
- **Windows PowerShell**：
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
  > 若遇「系統上已停用指令碼執行」錯誤，請先執行下方指令再啟用：
  > ```powershell
  > Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
  > .\venv\Scripts\Activate.ps1
  > ```
- **Windows CMD**：
  ```cmd
  venv\Scripts\activate.bat
  ```
- **macOS / Linux**：
  ```bash
  source venv/bin/activate
  ```

成功後終端機左側會出現 `(venv)` 前綴。

### 3. 安裝 PyTorch 與相依套件
在 `(venv)` 啟用狀態下安裝：
- **無 NVIDIA 顯卡（CPU 版本，下載較小較快）**：
  ```powershell
  pip install torch --index-url https://download.pytorch.org/whl/cpu
  pip install -r requirements.txt
  ```
- **有 NVIDIA 顯卡（CUDA GPU 加速）**：
  ```powershell
  pip install -r requirements.txt
  ```

### 4. 建立向量資料庫 (Ingestion)
將您的 Markdown (`.md`) 或純文字檔 (`.txt`) 放入 `resource/` 目錄（支援任意深度的子資料夾分類），然後執行：
```powershell
# 首次建立向量資料庫（會自動下載 embedding 模型）
python ingest.py

# 若有新增、修改或刪除 resource/ 下的檔案，或更換嵌入模型後，請加上 --rebuild 強制重建索引
python ingest.py --rebuild
```
> 💡 若是透過網頁平台的「📝 知識庫編輯器」新增或儲存 `.md` 文件，系統會自動呼叫 `ingest_single_file` 即時增量同步至 ChromaDB，無需手動重建。

### 5. 啟動平台 (Launch)

#### 🌟 方式 A：啟動 Streamlit 3D 整合平台 (推薦)
```powershell
streamlit run app.py
```
- 啟動後瀏覽器會自動開啟 **`http://localhost:8501`**。
- 首次在「智能問答」提問時，系統會從 Hugging Face 下載 `Qwen/Qwen2.5-1.5B-Instruct`（約 3 GB）並載入 PyTorch，之後會保留於本機快取（`~/.cache/huggingface/`）離線使用。
- 包含四個互動頁面：**3D 首頁 (Home)**、**智能問答 (Chat Assistant)**、**3D 空間與棧板計算器 (Simulator)**、**知識庫編輯器 (Document Editor)**。
- 在終端機按下 **`Ctrl + C`** 即可停止伺服器。

#### 💻 方式 B：啟動終端機互動式問答 (CLI)
```powershell
python main.py
```
- 於終端機輸入問題即可進行即時串流問答與來源引用檢索。
- 輸入 `q` 或按 `Ctrl + C` 即可離開。

---

## 🛠️ 常見問題排解 (Troubleshooting)

- **PowerShell 無法執行 `Activate.ps1`**：
  先執行 `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` 暫時放行目前視窗的腳本執行權限，再執行 `.\venv\Scripts\Activate.ps1`。
- **`venv` 報錯找不到 `python.exe`（例如專案資料夾被移動或從其他電腦複製）**：
  刪除舊的 `venv/` 後重新建立並安裝套件：
  ```powershell
  Remove-Item -Recurse -Force venv
  py -3.13 -m venv venv
  .\venv\Scripts\Activate.ps1
  pip install torch --index-url https://download.pytorch.org/whl/cpu
  pip install -r requirements.txt
  ```
- **ChromaDB 報錯向量維度不符 (Embedding dimension mismatch)**：
  若先前使用其他嵌入模型建立過 `chroma_langchain_db/`，請執行 `python ingest.py --rebuild` 重建向量索引。
- **CPU 生成速度較慢或記憶體吃緊**：
  可在 `config.py` 將 `LLM_MODEL` 改為更輕量的 `Qwen/Qwen2.5-0.5B-Instruct`，或調低 `MAX_NEW_TOKENS`。
- **在 `resource/` 新增文件後 AI 查不到內容**：
  請確認檔案副檔名為 `.md` 或 `.txt`，並執行 `python ingest.py --rebuild` 重新建立向量索引。

---

## 📄 授權條款 (License)

This project is developed for internal enterprise knowledge retrieval and logistics simulation.  
Created by Stanley.

