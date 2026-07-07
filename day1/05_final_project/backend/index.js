// Node.js day1/05_final_project/backend/index.js
// 간단한 Express 서버(Phase 0): 헬스체크 및 더미 API 응답 제공

const express = require('express');
const cors = require('cors');

const app = express();
app.use(cors());
app.use(express.json());

const PORT = process.env.PORT || 3000;

app.get('/', (req, res) => {
  res.send({
    status: 'ok',
    service: 'publishing-edit-guide',
    message: 'Backend up. Use POST /api/v1/analyze with { requestText, contextFiles?, options? }'
  });
});

// 더미 analyze 엔드포인트: 실제 LLM 연동 전까지 사용
app.post('/api/v1/analyze', (req, res) => {
  const { requestText = '', contextFiles = [], options = {} } = req.body || {};

  // 더미 응답 스키마 (PRD와 일치하는 형식의 예시)
  const dummyResponse = {
    summary: `Received request: ${requestText}`.slice(0, 100),
    targets: contextFiles.length ? contextFiles.map(f => ({ path: f.path })) : [],
    snippets: contextFiles.map(f => ({
      file: f.path,
      before: f.content.slice(0, 400),
      after: f.content.slice(0, 400) // 실제 로직에서 차이를 만들어야 함
    })),
    regexRules: [
      {
        description: '예시: 특정 이미지 파일 버전 교체',
        pattern: '(img_02\\.jpg)(\\?v\\d+)?',
        replacement: '$1?v2'
      }
    ],
    commands: {
      sed: "sed -E -i.bak 's|(img_02\\.jpg)(\\?v[0-9]+)?|\\1?v2|g' path/to/file"
    },
    commitMessage: 'chore(images): bump img_02.jpg to v2',
    checklist: [
      '이미지 최적화(용량 확인)',
      '브라우저 크기별 미리보기(모바일/데스크톱)',
      '링크 및 버튼 동작 확인',
      '빌드 에러 없음 확인'
    ],
    metadata: {
      imageVersionApplied: options.imageVersion || 'img_02.jpg?v2'
    }
  };

  return res.json(dummyResponse);
});

// 더미 generate-patch 엔드포인트
app.post('/api/v1/generate-patch', (req, res) => {
  // 클라이언트에서 snippets를 보내면 unified diff(또는 .patch 텍스트)를 생성해 반환
  // 현재는 예시 텍스트 반환
  res.json({
    patchText: '--- a/path/to/file.html\n+++ b/path/to/file.html\n@@ -1,3 +1,3 @@\n-<img src=\"/assets/img/img_02.jpg\">\n+<img src=\"/assets/img/img_02.jpg?v2\">\n'
  });
});

app.listen(PORT, () => {
  console.log(`publishing-edit-guide backend listening on http://localhost:${PORT}`);
});